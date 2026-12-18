# Listing Screen — Figma Notes

Tier: **Template** · Product area: **Control Centre / Listing Screens**
Built 2026-09-17 (Pass 1 — Default view).

## Figma Node

| Item | Value |
|---|---|
| File key | `Lus07xi8pPXLN87sQIyrEt` (Affino — Design System) |
| Page | `3644:125909` — "Listings" |
| Built this pass | `3645:148870` (Default · Desktop) · `3648:161126` (Default · Mobile) |
| Datatable type | `3648:164786` (Orders · Desktop · Scroll) · `3648:164467` (Orders · Mobile · Trigger) |
| Shell | `3644:127733` — "CC Shell" (shared with ControlScreen) |
| Full-width template | `3788:16762` (Default · Desktop, flush) — built 2026-09-23, see "Full-width template" below |

## Why this template exists

Roughly **400 Control Centre screens** are this one layout. They differ in only two
things: which **datatable Type** renders, and which **default filters** show. Both are
config (`listing-data.js`), not markup — so a new screen is a new config entry, not a
new template.

## Variant matrix

The Listings page holds 19 screen frames in three rows. Pass 1 built row 1 only; the
rest are the interaction set and are deliberately deferred (designer's scoping call,
2026-09-17 — "build the screen … then we can work through all of the functionality").

| # | Screen | Desktop | Mobile | Status |
|---|---|---|---|---|
| 1 | Default | `3645:148870` | `3648:161126` | **Built** |
| 2 | Filter Active | `3645:148871` | `3650:166012` | Pass 2 |
| 3 | Wrapping + Multiple Filters | `3645:151046` | `3650:167527` | Pass 2 |
| 4 | View Dropdown | `3645:153953` | `3650:168587` | Pass 2 |
| 5 | New View | `3645:156799` | `3650:169668` | Pass 2 |
| 6 | Save View | `3645:155718` | `3650:170677` | Pass 2 |
| 7 | Actions Menu | `3645:157810` | `3650:171678` | Pass 2 |
| 8 | Datatable Expanded | `3645:158905` | `3650:173002` | Pass 2 |
| 9 | Filter Dropdown / Text | `3664:13374` | — | Pass 2 |
| 10 | Filter Dropdown / Select | `3664:14458` | — | Pass 2 |
| 11 | Filter Dropdown / More Filters | `3664:15491` | — | Pass 2 |

Note: much of rows 2–11 already exists in the **FilterBar** pattern, which was built
from this same page. Pass 2 is finishing and wiring it, not building it cold.

## Template shell — paint values (skill Step 3a)

Every value below traces to a `get_design_context` fetch, not to intuition.

| Wrapper | Property | Figma binding | Applied |
|---|---|---|---|
| Page ground | background | `--cc-ui-primary-bg` | `.cc-control__page` (ControlScreen, reused) |
| Page content | padding | `--ao-spacing-6` (24px) | `.cc-control__page` — already correct, not overridden |
| Content column ("Frame 1") | flex-direction | column | `.cc-listing` |
| Content column | gap | `--ao-spacing-4` (12px) | `.cc-listing` |
| Chrome — top nav | background | `--cc-header-primary-bg` | TopNavigation (reused) |
| Chrome — header band | background | `--cc-header-secondary-bg` | `.cc-header` (reused) |
| Chrome — header band | min-height / padding | `--ao-spacing-11` / `--ao-spacing-5` | `.cc-header` — already correct |
| Header title | font / size / tracking | `--ao-font-title` bold · `--ao-font-fixed-xl` · `--ao-tracking-3` | `.cc-header__title` — already correct |

The shell is **not forked**. In Figma, ControlScreen and every listing screen are
instances of the same `CC Shell` component, so `ControlScreen.css` is linked and its
`.cc-control__*` classes are reused — the same approach SeatingPlanner takes.

`.cc-control__page` already supplies the `cs-page` container context and
`isolation: isolate`, so an open FilterBar dropdown paints above the table for free.

## The header is a contextual override

`get_design_context` on the Chrome instance returns the CC Shell component's **default**
header — avatar, user details, Logout / View Site. The rendered frame shows **none of
it**: just the title "Orders". The screenshot is authoritative. Built as a title-only
`.cc-header--control`, which needed no new CSS, only fewer children.

This is worth remembering for the other ~400 screens: the listing header is always a
bare title.

## Token gaps and Figma-side slips

All three were raised as STOPs and resolved by the designer on 2026-09-17.

| # | Finding | Where | Resolution |
|---|---|---|---|
| 1 | `--spacing-5` **primitive** (not `--ao-spacing-5`) bound to the ORDER NO header + body cells | `3648:164918`, every ORDER NO cell | Normalise to `--ao-spacing-5`. **Figma still needs fixing.** |
| 2 | Raw `px-[12px] py-[8px] gap-[8px]` — unbound — on the ACCOUNT CODE / QTY / ORDER TOTAL header cells, where the other three headers bind `--ao-spacing-5` / `--ao-spacing-2` | `3648:164936/164942/164948` | Normalise all six to `--ao-spacing-5` / `--ao-spacing-2`. This also removed a real 4px header/body misalignment visible in the design. **Figma still needs fixing.** |
| 3 | Mobile customer role bound to raw `12px` | `3648:164504` | Normalise to `--ao-font-fixed-xxs`. **Figma still needs fixing.** |

Mobile header tracking is a raw `0.6px`; that is `--ao-tracking-7` (0.05em) at the 11px
font size, so the token is used. Letter-spacing is in any case a documented raw-px
exception.

## Contextual overrides (Case B)

| Element | Base component | Override | Why not a variant |
|---|---|---|---|
| Account chip | `btn btn--tertiary btn--sm` | `border-color: var(--ao-border-secondary)` | Tertiary's own border token is transparent in every mode. Designer's call: scope it, don't add a Button variant. |
| Initials avatar | `avatar avatar--initials` | brand palette (`--ao-surface-brand-soft-extra` / `--ao-text-brand`) | The Avatar component's own `--initials` is the **info** palette. Applied by analogy with the chip; flagged for the designer to formalise if it turns out to be house style. |

## Column widths are intrinsic, not the Figma pixels

Figma fixes ORDER NO 114, QTY 100, kebab 48, checkbox 32, and min-widths of 250
(CUSTOMER) / 170 (ACCOUNT). None maps to an `--ao-*` token, so writing them would breach
the hardcoded-dimension rule. `.datatables__col--hug` shrink-wraps the narrow columns and
the wide ones absorb the remainder — same visual result, and it holds at every width,
which matters because the content column resizes with no window resize (CLAUDE.md §4a).

## Responsive

Container queries only — no `matchMedia`, no viewport media query. Mobile keeps
**ORDER + CUSTOMER**; the other four columns move into the kebab detail row, which the
renderer builds from the same column list that produced the header, so the two cannot
drift.

Measured at 390px viewport (in-shell, not the component's own 384px canvas): content
column 338px → datatable 275px → table 273px, `scrollWidth === clientWidth`, no overflow.

Two fixes were needed to get there, both found by measuring rather than eyeballing:

1. The row-edit button was built as `btn--icon` (40px). Figma's node is `2926:3566` —
   the Secondary `Icon Only=True, Size=xs` variant, i.e. the stock **`btn--icon btn--xs`**
   (24×24). The wrong size cost 28px and pushed the kebab column off-screen.
2. The mobile kebab cell needed `padding-inline: var(--ao-spacing-0)` per Figma. The
   first attempt silently lost the cascade: `.datatables--orders td.<class>` is (0,2,1)
   against the blanket cell rule's (0,2,2) — equal class count, more elements, so the
   blanket rule won. `.table` was added to the selector to lift it to (0,3,1).

Figma also shortens the ORDER NO header to "Order" on mobile. CSS cannot swap text and
JS must not read a container query, so both strings are rendered and the container query
picks one (`.datatables__label--full` / `--short`).

## Demo chrome: no theme cog on this screen

This template loads **`src/styles/theme-param.js`**, not
`src/components/dark-mode-toggle.js` — the only CC screen that does.

Both apply the saved theme from `<head>` before first paint, using the same
`demo-theme` localStorage key, so the light/dark choice still follows a visitor
here from any other page. The difference is that `dark-mode-toggle.js` also
injects the **demo toolbar** — the fixed gear tab pinned to the right edge.
Dropped at the designer's request (2026-09-17): this template is the shell for
~400 real Control Centre screens, and a demo affordance floating over it reads
as part of the product rather than as demo furniture.

The in-product control is unaffected — the **User Menu dropdown still carries
its ThemeToggle** (Figma HeaderGroup `4146:6685`), driven by `ThemeToggle.js`.
That is the real light/dark switch for this surface; only the demo tab is gone.

Other CC screens keep their cog; nothing shared was changed.

## Page padding and the scrollbar gutter

`.cc-control__page` scrolls and sets `scrollbar-gutter: stable`, which reserves
a 15px gutter on the **end edge only**. ControlScreen compensates by trimming
`padding-right` at both breakpoints, so the content sits evenly against it.

| Breakpoint | padding L | padding R | + gutter | visual L / R |
|---|---|---|---|---|
| Desktop (≥768) | `--ao-spacing-6` (24) | `--ao-spacing-4` (12) | 15 | 24 / 27 |
| Mobile (≤767) | `--ao-spacing-4` (12) | `--ao-spacing-0` (0) | 15 | 12 / 15 |

The mobile row was `--ao-spacing-2` (6px) until 2026-09-17, which read as
**12 / 21** — a 9px lean, three times the desktop tolerance, and present on
every CC screen rather than just this one. Fixed in `ControlScreen.css` so all
of them benefit.

**Exactly even is not reachable by trimming at mobile**: the reserved gutter
(15px) is already wider than the 12px left padding, so the only symmetric
option is `scrollbar-gutter: stable both-edges`, which costs 15px of content on
each side of a 390px screen. Deliberately not taken.

**Do not re-declare `padding` on `.cc-control__page--listing`.** It has the same
specificity as `.cc-control__page` but loads later, so a shorthand there wins
and silently restores the untrimmed right padding — which is exactly how the
39px right gap arose on 2026-09-17.

## Filter pickers — which dropdown each chip opens (2026-09-17)

Figma `3681:99951` ("Filter Dropdown / Options") shows a chip's picker anchored
under it. The assignment per filter is the designer's (2026-09-17), and every
Type is **already built** in `src/patterns/FilterDropdowns/` — nothing new was
drawn or written for this screen.

| Filter | Asked for | FilterDropdowns Type | Node | `type` in config |
|---|---|---|---|---|
| Customer | selection options w/subset | Select Options w/subtext | `3039:5628` | `select-options` |
| User Code | predictive text | Predictive Text Options | `3039:5625` | `predictive` |
| Account | multi select | Multi Select | `3039:5629` | `multi-select` |
| Account Code | predictive text | Predictive Text Options | `3039:5625` | `predictive` |
| Order No. | text | Text | `3039:5633` | `text` |
| Add Filters | more filters | More Filters | `3039:5637` | `more-filters` |

Two notes on the mapping:

- **"w/subset" → w/subtext.** Figma has no "subset" type; `Select Options
  w/subtext` is the one that renders a name plus a secondary line, which is what
  the Customer rows need (name + account · code). Read as a typo.
- **Plain `Predictive Text` (`3039:5638`) does not exist in code.** The pattern
  consolidated it into `Predictive Text Options` on the grounds that predictive
  always reveals options — so both predictive filters get that Type.

**It is config, not markup.** Each filter in `listing-data.js` names its `type`;
`ListingScreen.js` `FILTER_PANELS` maps that to the pattern's markup. Assigning a
different picker to a filter is a one-word change, which is what makes this
survivable across ~400 screens.

### Initialisation order

The chips are rendered by `ListingScreen.js` on `DOMContentLoaded`, which is
**after** `FilterItem.js` and `FilterDropdowns.js` have already auto-initialised
whatever was in the static markup. The rendered nodes would therefore be inert.
`ListingScreen.js` dispatches `listing:rendered` and a module listener
re-initialises — **scoped to the new nodes**, because `FilterItem.init` has no
idempotency guard and re-running it over the document would bind every existing
chip twice. (`FilterDropdowns` does guard, via `__filterDropdowns`.)

`Type=More Filters` carries no `data-filter-dropdowns` attribute and is not
initialised — correct, not a miss: it is chips only, with no select, predictive,
search or apply behaviour. The pattern's own demo has it the same way.

## Files

| File | Role |
|---|---|
| `ListingScreen.html` | Full screen. Shell copied from ControlScreen (same Figma component); page content is the listing. |
| `ListingScreen.css` | Only the content column. 63 lines — everything else is reused. |
| `ListingScreen.js` | Config-driven renderer: thead, tbody, detail rows, pagination. |
| `listing-data.js` | Column config + default filters + rows + paging. **The swap point for real data.** |
| `Datatables.css` | `.datatables--orders` lives with its component, since Type=Orders is a Datatables variant. |

## Backend handover

Markers: `listing-default-filters`, `listing-export`, `listing-orders-rows`.
Contract sketch in `listing-data.js`; rows are shaped from the live
`/control/orders` screen so the mapping is one-to-one. See HANDOVER.md.

## Full-width template (2026-09-23)

Figma `3788:16762`, drawn "to allow maximum space". The review found it is **the same screen**:
the same CC Shell, FilterBar, Datatables, rows, pager and title. Only the shell spacing and the
card chrome differ. So it is built as one attribute on the same DOM. It is not a fork.

**Designer decisions:**
- Ship it as a separate template type now.
- Build it so a toggle later is a one-line switch. The toggle is still being agreed with the
  wider team.
- Leave the menu alone. Figma draws it as a rail only; that is deferred.
- Apply it to all four listing screens.

### The switch

| | |
|---|---|
| Attribute | `data-listing-template="standard\|full"` on `.cc-listing`, plus `.cc-control__page--flush` on the page for `full` |
| Set by | `applyTemplate(root, name)` in `ListingScreen.js`, from `config.template` (default `'standard'`) or `?template=full`. **Since 2026-09-24 the shell half (flush page, no chrome rule) is the shared `ccWidth.apply()` in `ControlScreen/control-width.js`**, which the Seating Planner uses too |
| Toggle contract | a future control calls `applyTemplate` again and persists the choice. **Kept out of the backend handover notes** (no `TODO(backend)` marker, no HANDOVER / manifest entry) until the designer says to add it — 2026-09-23 |
| Not `data-layout` | that name is taken twice already: Media's listing/grid switch, and chat minimised mode, which also shrinks the fluid fonts. This frame keeps them |

Nothing in the JS branches on the template:
- The column fit re-measures by itself, because its ResizeObserver sees the table widen.
- The sticky offsets read `--cc-listing-pad-top`: spacing-6 by default, spacing-4 below 768px,
  0 on full. That one variable replaced four hard-coded copies of the page padding.

### Shell values (skill Step 3a) — all bound, no token gaps

| Wrapper | Property | Token |
|---|---|---|
| Content slot (page) | fill · padding | `surface/primary` → `--ao-surface-primary` · 0 |
| Content slot (page) | top stroke | `border/secondary`. `.cc-control__chrome` already draws it, so nothing is added |
| Frame 1 (`.cc-listing`) | gap | 0 |
| FilterBar | radius · stroke | none · bottom only, `--ao-border-secondary` |
| FilterBar rows | padding | T `spacing/0`, L/R `spacing/5`, B `spacing/4`; no divider between the rows |
| Datatables | radius · stroke | `--ao-radius-md` kept · bottom only, `--ao-datatable-table-border` |
| CC header (chrome) | bottom border | **none** — `.cc-control__chrome--flush` (designer, 2026-09-23) |
| Filter chips | FilterItem `Rounded` | **False** (`--ao-radius-md`) — rendered without `filter-item--rounded` via `chipShape` in `applyTemplate()`; standard stays Rounded=True |
| Toolbar / footer | padding | unchanged from standard |

The rules use **child combinators**. A Multi Select Table filter picker has a `.datatables` of
its own inside the FilterBar. Measured: a descendant selector gave those hidden pickers the flush
border too.

### Extrapolated, not drawn

**Below 768px.** Figma has no mobile frame for this template. The rows keep the designer's mobile
row padding (spacing-3, 2026-09-21) on the sides and bottom, with the flush top. Revisit this if
a mobile frame is drawn.

### For the designer

- **Right edge.** The page keeps its reserved scrollbar gutter (15px classic), so the content
  stops 15px short of the ActionsMenu rail. Figma runs it to the rail. Dropping the gutter would
  shift the layout whenever the page starts or stops scrolling.
- **Dark mode.** The flush page is `--ao-surface-primary`. In dark that is a darker slate than
  the CC header band above it, so there is a visible tone step at the chrome line. Light mode has
  none, because both are white there. Figma has no dark frame to check this against.

### Verified (headless, 2026-09-23)

**Every screen, both templates, at 1400 / 1024 / 600:**
- horizontal overflow is 0
- the header and the selection bar pin at 0.0px from the scroller edge
- the header sits 0.0px under the bar
- a row does not move when you tick it

**Column fit.** The full template shows as many columns as standard or more at the same width,
because the table is wider:
- Orders at 1024: 7 against 6
- Articles at 1400: 8 against 7
- Media at 1024: 7 against 6

**Full template spot checks:**
- search narrows the rows and restores them
- select-all shows the bar ("20 items selected")
- Edit Columns opens and lists its columns
- the rows carry their record links
- `?template=full&layout=grid` renders 25 tiles, flush

**Edit Columns is base size on both templates.** It is 40px, with `btn--sm` removed on all four
pages (designer, 2026-09-23).

## Shadows off, 40px page-size select (2026-09-23)

The designer's calls, applied to **both** templates:

**Every shadow added on 2026-09-23 is removed for now.**
- `shadow/2xs` came off the Input, the secondary Button and the views select. These were
  component-wide, so every screen that uses them changed.
- It also came off the Media grid's card buttons and card checkbox.
- `shadow/sm` came off the pinned selection bar and the pinned table header.

The pinned header keeps its own bottom line, because `th::after` still draws it. The `--stuck`
classes are still set, so a shadow can come back as one declaration.

**The "Show [20]" page-size select is 40px**, the base button height. The Orders override that
made it 32px is gone from Datatables.css. The full-width frame `3788:16762` draws it at 40.

**Flagged, and made worse by this change.** On a Media grid card with no image (PDF, ZIP,
audio), the tertiary card buttons match the empty box behind them. `shadow/2xs` was their only
edge, so on those cards they are now invisible until hovered. See "One collision, flagged not
fixed" in the grid view section below.

**Chips on full width are Rounded=False.** Figma defines `Mouseover` and `Filter Dropdown
Active` on the Rounded=True shape only. The code applies the same hover and open paint to the
square chips, because FilterItem's hover rule does not depend on the shape. This needs a
Figma-side check.

Verified headless on all four screens, in both templates and both themes:
- no element inside the page has a box-shadow at rest
- `th::after` has no box-shadow
- the page-size select and Edit Columns are both 40px
- chips measure 100px radius on standard and 8px on full
- the chrome bottom border is 1px on standard and 0 on full

## Still open

- **Pass 2**: filter dropdowns, apply/clear, sort, paging, the view menus, row expand.
- **Figma fixes**: the three binding slips above.
- **Mobile frame `3648:161126` is titled "Articles"**, not "Orders" — stale title on the
  designer's side. Built as "Orders" to match the desktop frame and the live screen.
- **Pagination active state**: Figma paints it `--ao-datatable-table-footer-bg`, which in
  CC **light** resolves to the same white as the pagination container — so weight alone
  carries the state. `aria-current="page"` is set, but this is a contrast question for
  the designer, not something to "fix" in code.


## Filter selection + Add Filters (pass 2b)

- **Account starts fully deselected.** Its chip therefore renders Default, and
  ticking 1–3 boxes lists them, 4+ rolls up to `<first>, and N more` — the
  rollup is FilterItem's, not this screen's (see FilterBar notes).
- **Add Filters moves a facet onto the bar.** `LISTING_ORDERS_MORE_FILTERS` is
  now a list of full filter configs rather than bare names, because a chosen
  facet needs the same `type`/`options` as a default filter to open a working
  dropdown. `init()` works on a shallow copy of both filter arrays so
  `LISTING_SCREENS` still describes a *fresh* screen afterwards.
- **`FilterDropdownItem.js` must be loaded.** It carries the option rows' click
  handler; FilterDropdowns.js does not. Without it the pickers open and nothing
  can be selected, silently.

### Open with the designer

The five default filters have assigned dropdown types (Customer = Selection
Options, User Code / Account Code = Predictive, Account = Multi Select,
Order No. = Text). The nine More Filters facets have **not** been assigned one,
so each carries `type: 'text'` — the only type needing no invented option list.
Three clearly want a date picker, which FilterDropdowns already provides
(Date Range / Date In the last / Date Equal To) but this screen does not yet
build; the status/method/type facets want Multi Select once their real option
lists are known. Each is a one-word change in `listing-data.js`.


## Table filtering (pass 2c)

Front-end filtering over the mock rows, so the screen is demonstrable before a
backend exists. `TODO(backend:Listing)` in `listing-data.js` marks the seam:
the real `/control/orders` filters server-side and returns the counts with the
rows, at which point `field` becomes the query-parameter name and
`applyFilters()` goes away.

**Config, not code.** Each filter carries a `field` naming the row property it
tests (`customer.name` walks into the object), so nothing in the renderer knows
an Orders column from a Contacts one.

| Filter | Type | Field | Match |
|---|---|---|---|
| Customer | Selection Options | `customer.name` | exact, any of |
| User Code | Text | `userCode` | contains |
| Account | Multi Select | `account` | exact, any of |
| Account Code | Text | `accountCode` | contains |
| Order No. | Text | `orderNo` | contains |

A **Text** filter is a search — one typed fragment, matched loosely. Every
other type is a pick-list whose values came from the row data itself, so they
match exactly, and several picks mean "any of these". Filters combine with AND.

`User Code` and `Account Code` were Predictive; the designer moved both to
plain Text on 2026-09-17. `userCode` has no column — it exists only so that
filter has something to test.

**Values arrive by event, not by reading the chip.** `FilterItem`'s label rolls
4+ values up into `<first>, and 3 more`, which is lossy, so the bar announces
`filter-bar:change` (`{ name, values }`) on every commit and clear.

**A field-less filter is not active.** It cannot narrow the table, so it must
also not make the footer report a count it did not produce — the nine More
Filters facets are all in that position until they get types and fields.

### Empty state — flagged

`TODO(design:Listing)`: **Datatables has no empty state in Figma.**
`.cc-listing__empty` mirrors EventPicker's `Type=Event Picker (no results)`
(3108:6659) token for token, that being the established treatment on the CC
surface, rather than inventing a second one. It wants a Datatables variant of
its own.

Note the cell keeps table display and the flex column is a `div` inside it: a
`<td>` set to `display: flex` leaves table layout and then ignores its own
`colspan`, collapsing the empty state into the first column.


## Saved views (pass 2d)

A view IS a filter set: which filters are on the bar, in what order, holding
what values. FilterBar owns the list and its rows; the screen owns what a row
MEANS, so snapshots live here in a `WeakMap` keyed by the row element.

- **Save view** → names the view → the snapshot is taken and the row selected.
- **Selecting** a view restores its snapshot: the filter list, the More Filters
  remainder, and every value. Chips are rebuilt (this is the one case where a
  full chip re-render is right) with their pickers already showing the restored
  state — ticked checkboxes, filled fields, selected option rows — which is why
  the panel builders take the values.
- A row with **no snapshot** — the shipped mock views, or a brand-new empty one
  — stands for the unfiltered listing.
- After restoring, `bar.resetSaveView(values)` re-baselines, so the Save view
  CTA is not owed. Change something and it returns; undo the change and it goes
  again.

The bar establishes its baseline before these chips exist, so the screen also
calls `resetSaveView` after the FIRST render — otherwise the bar reads the
initial chips as a change and offers to save the view it just opened on.

TODO(backend:Listing): in memory, like the rest of the saved-views mocking.
→ `POST /control/orders/views { name, filters:[{name,values}] }` and
`GET /control/orders/views`.

Also fixed here: FilterBar's empty-view rule hid `.filter-bar__chips > .filter-item`,
but a chip with a picker is WRAPPED in `.filter-bar__chip`, so the listing's
chips stayed visible in an empty view. The wrapper now carries
`.filter-bar__chip--add` so the rule can spare the Add Filters chip.


## Search (pass 2e)

Free text narrows the table alongside the chips — a search inside a filtered
view searches that view, not the whole listing. The threshold lives in
FilterBar; the screen just reacts to `filter-bar:search`.

**What it looks at is derived from the COLUMN config, not the row object.**
Scanning the row would match things the table never shows: every row would be a
hit for "photos", because that is in the avatar URL. So `searchableText()` walks
the columns and reads `text` / `chip` values plus a `user` cell's name and role.

By the same rule the hidden `userCode` is **not** searchable — it is not on
screen, and it has its own filter chip. Worth a check with the designer if the
expectation is that search reaches fields the listing does not display.

**Search is not part of a saved view**, and survives switching between them: a
view is a filter set, and the search is a transient look inside whichever view
is open. It therefore does not make the Save view CTA appear either.


## Real Orders schema (pass 3)

Columns and filters are now the live screen's, read from the Affino source
(client_key Comrz). Provenance is recorded at the top of `listing-data.js`.
Mark, 2026-09-18: replicate the DATA; the presentation and interaction move
to the new design system — "that is the task".

### What is a reproduction

- **20 data columns** from `OrderProcessingDef.cfm` (`CProperties`, rows
  flagged `l`), plus Account / Account Code which are present on the
  standalone screen and suppressed only when embedded on an account record.
- **Seven sortable columns**, the explicit `hs` whitelist from
  `OrderProcessings.cfm`: `OrderNo.` `Date` `Customer` `Account` `Value`
  `Status` `PaymentStatus`. Everything else silently falls through, so Qty,
  Order Total and Tax carry no sort control however sortable they look.
  Default `Date` descending.
- **Six default filters** — the live "Simple Search" form. Customer and
  Order Owner are autocompletes (→ Predictive); User Code, Account, Account
  Code and Order No. are plain text. Customer and User Code are DIFFERENT
  fields shown at once, as are Account and Account Code.
- **47 advanced filters** with their real widget types and, where the source
  defines them statically, their real option lists (Order Status ×16,
  Payment Status ×3, Order Type ×2, Sub Order Type ×7, Order Method ×2 …).
  DB-lookup option VALUES are mock; the names and types are not.
- `TaxRule` is deliberately absent — accepted by the controller and used in
  the query, but no form renders a control for it. Building one would be
  inventing UI.

### What is new, and says so

- **The chip bar.** The live screen swaps a Simple form for an Advanced one
  behind a `+`; it has no default-chips / Add-Filters model.
- **The search field.** The live `Search` param is an `<input type="submit">`
  — the code only tests `Len(Trim(url.Search))` to mean "a search was
  submitted". There is no keyword box on that screen at all.
- **Edit Columns.** No column picker and no per-user column preference exist
  today. Built as a working prototype at Mark's direction.

### Progressive columns

Every column carries a `tier`; tiers reveal as the TABLE widens (~180px
steps, `@container` on the datatable's own inline size). Tier 1 is the row's
identity and is always present. Measured: 5 columns at a 420px page, 22 at
2300px. At a 900px page the table is NARROWER than at 700px because the CC
sidebar expands — a viewport query would show more columns in less space,
which is the §4a failure mode exactly.

Edit Columns answers a different question from the tier: the tier decides
whether there is ROOM, the picker whether a column is WANTED. A wanted
column with no room still hides, and the panel says "No room at this width"
rather than showing a tick against something invisible. That state is read
back off the DOM (hidden `th` without `--off`) rather than by re-deriving
the breakpoints in JS, which would drift from the stylesheet. The notes
refresh from a `ResizeObserver` on the table, never `matchMedia`.

Order No. and Customer are locked in the picker — without them the table is
a list of anonymous rows.

TODO(backend:Listing): column choices are in memory, like the saved views.


## Sort, paging and column widths (pass 4)

Display follows best practice, not the live screen — Mark, 2026-09-18: "we
dont need to follow what the old one does in terms of display. its just about
the data." So the live `SELECT TOP 500` cap is deliberately NOT reproduced;
paging here covers the whole result set.

**Order of operations: filter → sort → page.** Paging first would sort only
the visible slice; sorting first would page a list the filter is about to
change. Any of the three resetting to page 1 where the old page number stops
meaning anything (a new filter, a new search, a re-sort) — except rows-per-page,
which recomputes the page so the first visible row stays on screen: 20 → 50
while reading page 4 should widen the view around where you were.

**Sorting** is by VALUE, not rendered text — "£1,000.00" sorts before "£9.95"
as a string. A value counts as numeric only if the whole of it is one, so
"£9.95" and "100412" are numbers while "EXT-0412" and "Paid Full" are not. A
second click on the same column reverses; a first click on a new one starts
descending, which is what a date or a value is usually wanted by.

**Pagination is windowed** — first, last, current ± 1, gaps elided, constant
width so the control does not resize as you page: `1 2 3 4 … 14`,
`1 … 6 7 8 … 14`, `1 … 11 12 13 14`.

**140 mock rows**, generated deterministically from the ten seed rows, so
paging and sorting are demonstrable and a screenshot stays reproducible.

### The Customer column squeeze — what it actually was

Not a share-of-slack problem. `Table.css` sets `white-space: nowrap` on every
`th` and `td` so a wide table scrolls rather than squashes. Right for a code
or a date; wrong for "Awaiting Payment Confirmation", which on its own made
the table 1281px inside a 1055px container. Once the table overflows there is
no slack at all, and every fluid column collapses to min-content — Customer
rendering as "Mari…" was that, not a width share.

Three changes, in the order they mattered:

1. **`--snug`**: shrink-to-fit that unsets the nowrap, for the enumerated
   columns. Setting `width: 1%` alone did nothing, because the nowrap it was
   meant to escape comes from the Table component, not from Datatables.css.
   Payment Status 240px → 118px, Order Status 173 → 105.
2. **Customer is the only fluid column** — everything else hugs or snugs, so
   it absorbs all the slack rather than an eighth of it.
3. **Tier thresholds re-tuned against measured widths** rather than an even
   180px step. Revealing a tier ~100px too early does not overflow the table,
   it silently starves Customer — which reads as a truncation bug rather than
   as a breakpoint being wrong, and is why these are measured.

Measured after: no overflow at any width from 420px to 2600px, Customer
between 169px and 569px, 5 columns up to 16.

**Known limitation:** the tier is width-only, so switching columns OFF in Edit
Columns does not promote the remaining ones into the freed space. Someone who
wants Pro Forma ID on a 1500px screen cannot get it by turning others off.
Making the reveal respond to how many columns are ON would fix it, and is a
bigger change than it looks — worth doing deliberately rather than now.


## Edit Columns: reordering, and the gap (pass 5)

### Drag to reorder

Each row in the panel has a grip. The row is made `draggable` only while the
pointer is on that grip, so the checkbox stays clickable and a stray drag on
the label does not start a reorder.

Only the LABELLED columns move — the checkbox, spacer, edit and kebab columns
are structure. The reorder happens on the labelled subset and is written back
into the slots those columns occupied, so structure stays put.

**Reordering also re-tiers.** A column's position IS its priority, so dragging
one to the front is how you say "show me this first". Without it, dragging a
tier-9 column to the top would leave it hidden until 2600px, which reads as
broken. Tiers are reassigned in pairs (`floor(i / 2) + 1`) to match the
thresholds in Datatables.css, and the first two columns — whatever they now
are — become the locked pair and are un-hidden if they had been switched off.
This also answers the limitation flagged in pass 4: a column you want on a
narrow screen is now reachable by dragging it up, rather than unreachable.

### The gap after hiding a column

Customer was the only column that could grow, so ALL the freed width pooled in
it: hiding one column stretched Customer from 267px to 372px, leaving a visible
gap between the name and the next column.

`max-inline-size` does **not** fix this — a max-width on a table cell is
advisory under `table-layout: auto`, and the column stayed at 372. Two changes
did:

1. Customer gets a **preferred** width (`width: var(--ao-size-6)`), not `auto`.
   Auto layout treats `width` as a preference, so it still shrinks when space
   is tight but stops growing at 320px.
2. A **spacer column** before the actions absorbs whatever is left. Nothing
   real stretches, the columns stay closed up, and the row rules still run the
   full width of the table.

The spacer is `role="presentation"` with no accessible name, so screen readers
do not announce an empty column.


## Columns are part of the view (pass 6)

Mark, 2026-09-18: editing the table "constitutes a possible new view
(workflow)" — so a column change is a view change and must surface the same
Save view CTA as a filter change.

The bar owns the CTA but must not learn what a column is, so it exposes
`setViewExtra(string)`: an opaque value folded into the signature it already
compares. The screen sends `columnState()` — the column key order plus the
hidden set — on every visibility toggle and every reorder, and before
re-baselining on a view switch.

Snapshots carry `columns` and `hiddenColumns` alongside the filters, COPIED
rather than referenced: reordering rewrites each column's tier in place, so a
stored reference would quietly follow the live table instead of preserving the
layout as saved.

Verified round trip: hide a column → CTA appears; restore it → CTA goes
(the signature is back at baseline, not merely "something happened");
reorder → CTA appears; save → CTA goes and the layout sticks; switch to All
Orders → the original column order returns; switch back → the saved layout
returns, CTA still hidden.


## Cell truncation and rhythm (pass 7)

Designer, 2026-09-18: Customer too wide, long enumerated values should
truncate, tighter line heights.

- **Customer's preferred width 320px → 240px.**
- **Enumerated values truncate** rather than wrap. The cap lives on an INNER
  span, not on the cell: `max-inline-size` on a `td` is advisory under
  `table-layout: auto`, so the column still sizes to max-content and nothing
  truncates. A block inside the cell has a max-content of its own, which is
  what actually caps the column. The full value stays in the `title`, and the
  kebab detail row deliberately does NOT truncate — it exists to show values
  in full.
- **Line heights**: `th` → `--ao-leading-xs` (16px), `td` → `--ao-leading-sm`
  (20px). Scoped to `.datatables--orders` rather than changed in `Table.css`,
  since the Seating Planner's tables use that component and were not part of
  this ask.

### Tier thresholds, re-measured (again)

Switching the enumerated columns from wrapping to truncating made them
**wider**, not narrower — a 160px cap plus padding beats a two-line wrap — so
the previous thresholds overflowed the table at every width past tier 4. That
does not present as overflow so much as Customer silently collapsing back to
127px, which is the same symptom as the original bug and a good reason to
measure rather than nudge.

Thresholds are now the measured cumulative width of every column up to that
tier, relaxed by ~55px. That 55 is the dial between "more columns" and
"roomier Customer" — the only number in the set that is a judgement rather
than a measurement. At a 1500px page it is the difference between 9 columns
with Customer at 199px and 7 columns with Customer at 240px.

Measured after: no overflow from 420px to 3800px; 6 columns at 420px, 23 at
3800px; Customer at its 240px preference everywhere except where space is
genuinely tight.


## Adaptive column fill (pass 8) — replaces the tier system

Designer, 2026-09-18: dead space where another column would have fitted, and
"I really want to make this a strong feature of the new listing screens."

The tier steps could never deliver it. CSS can only reveal a column at a width
chosen in advance, so between two steps the table always carried slack — ~400px
on a 780px table, room for two more columns. Deciding what fits means knowing
how wide each column WANTS to be, and only layout can answer that.

So the fit is measured:

1. **Measure** — show every column and put the TABLE at `width: max-content`,
   read each column's width, restore. One task, so nothing is painted.
2. **Fill** — walk the columns in order, adding each while it still fits.
   Stop at the FIRST that does not rather than skipping to a narrower one
   further down: order is priority, and a table showing column 8 but not
   column 5 reads as a bug.
3. **Verify and correct** — measure the result and drop the last column while
   the table is still over. A column's measured width is what it wants alone;
   beside different neighbours it can round a few pixels wider, which left one
   width 13px over. Checking the actual outcome beats padding the budget with a
   tolerance that would be wrong somewhere else.

Driven by a `ResizeObserver` on the table body, never `matchMedia` — the CC
sidebar changes this width with no window resize (CLAUDE.md §4a). This is the
case §4a allows JS for; a container query genuinely cannot express it.

### Two traps worth recording

- **Measuring with every column shown gives MIN-content, not natural width.**
  Twenty columns over-constrain a container-width table and each collapses:
  a column that renders at 125px measured 74px, so the fit let two more columns
  in than actually fit. The table has to go to `max-content` for the pass.
- **`width: 1%` on the enumerated columns had to go.** Shrink-wrapping every
  column means any width the fit does not use must pool somewhere — in Customer,
  which ballooned, or in a spacer column, which read as a gap. They are now
  `auto` and share the leftover between them, so there is never a visible gap;
  their content is still capped by `__truncate`, so a long value cannot dictate
  the width. **The spacer column is gone**, and with it the trailing dead space.

### Result

Gap is 0 at every width from 420px to 3800px: 2 columns at the narrowest, 20 at
the widest, and the table always exactly fills its container.

Both column controls feed it. Hiding Order Total promotes Account into the
freed space; dragging Invoices Sent to the top brings it on screen immediately
and pushes the last one off. `tier` is gone from the config — **order is
priority**, which makes the drag handle the control for "show me this first".


## Edit Columns: one heading, not a note per row

The panel used to put "No room at this width" on every affected row — up to
sixteen repetitions of the same sentence. Because the fit fills in ORDER,
everything without room is the tail of the list, so a single heading at the
cut says it once: above the line is on screen, below it is not.

It is the same `dropdown__label` as the "Columns" heading above it (designer,
2026-09-18).

The heading is PLACED into the list rather than the list being regrouped, so
the rows keep their order — which matters, because they are draggable and
dragging across the heading has to mean what it looks like it means.

Note a column switched OFF stays above the line: the heading is about room, not
about the tick. Hiding a fitting column promotes the next one above the line,
since the freed width is immediately re-fit.


## Five default chips, for every screen

`DEFAULT_CHIPS = 5` in ListingScreen.js. A screen's config may list more
filters as defaults — Orders lists the six its Simple Search form shows — and
the extras move to the FRONT of the More Filters panel rather than being
dropped. Order Owner is the first thing offered there, and adding it puts it
straight back on the bar.

The split happens once at init, not at render time, so everything downstream —
adding a filter, saving a view, restoring one — works on the real arrays and
never has to know about the limit. The limit lives in the template rather than
in `listing-data.js` because it applies to all ~400 screens.


## Removing a filter you added

Adding used to be one-way. The chip's face has no room for a remove control:
FilterItem's leading slot holds `+` while empty and `×` once values are set, so
a filter that is on the bar but has no value has nowhere to put one, and a
second `×` on the right would fight the chevron (designer, 2026-09-18 — "feels
clunky"). So removal lives in More Filters, which needs no new affordance:

**More Filters toggles.** The panel is a stable CATALOGUE: a facet no longer
leaves it when added, it turns solid with a check. Clicking it again takes the
filter off the bar. Add and remove are the same gesture in the same place.

A second route — a `Remove filter` action under Apply inside the chip's own
picker — was built and then taken out (designer, 2026-09-18: "just keep more
filters toggle for now"). One way in and out is enough while the pattern
settles; worth revisiting if removing turns out to be common enough that
opening Add Filters each time grates.

Removing drops that filter's values with it and re-filters the table — verified:
Order Status narrowed 20 rows to 9, removing it restored 20.

### Model change

`moreFilters` is a fixed catalogue and `config.added` holds the names the user
has put on the bar, in order. `defaultFilters` — what the bar renders and what
filtering looks names up in — is DERIVED from `baseFilters + added`. Saved views
snapshot `added` rather than the arrays, since the arrays no longer move.

### Flagged for Figma

- **FilterItem has no "already added" state.** Its slot is `+` or `×`, and
  neither means "on the bar, click to remove". Implemented as the solid Default
  treatment with a check; it wants a real variant.


## Edit Columns: no text selection

`user-select: none` on the whole `dropdown__panel--columns`. The rows are
draggable, and a drag that starts anywhere but the grip otherwise sweeps a text
selection across the list — which reads as the drag having failed rather than
as having missed the handle (designer, 2026-09-18).

Scoped to this panel rather than set globally: nothing in it is worth copying,
whereas a table of orders obviously is. Checkbox clicks and grip drags are
unaffected — both re-verified after the change.


## Date filters

Order Date / Payment Date / Delivery Date use the real DatePicker. The screen
now loads `DatePicker.css` + `DatePicker.js` and initialises pickers on
`listing:rendered` alongside the other late-rendered components — without that
the panel drew two inert readonly fields.

**Two date formats meet in the comparison** and both are parsed rather than one
pretending to be the other: rows carry ISO (`2026-09-28`, what a backend
returns) and DatePicker writes what it displays (`28 Sep 2026`).

**Either end may be blank** — an open-ended range is still a range. `valuesIn`
keeps both positions, empty included, because collapsing `['', '5 Sep 2026']`
to one value would be read as "from" rather than "up to". FilterItem drops the
empty half from the chip's label by itself.

The same code serves the numeric ranges (Order No. Range, Price Range), which
use the identical two-field widget — `toNumber` strips currency symbols and
separators so "£1,204.95" compares.

Measured: 20–28 Sep gives 18 rows, all within range; "up to 5 Sep" gives 94,
the latest being 2026-09-05.


## A removed facet kept looking active

Toggling a filter off in More Filters left its facet wearing FilterItem's
`--open` palette — highlighted, but with no tick. It alternated, which is why it
only appeared every other time: FilterItem toggles `--open` on every trigger
click, so the add left it on and the remove cleared it, or the other way round
depending on where the sequence started.

`markFacet` now clears `--open` and `aria-expanded` on both paths. A facet is a
BUTTON, not a chip with a picker of its own — it should never carry that state
at all, whichever way it is being toggled.

Verified across four consecutive toggles: every removed state is identical to
the initial one, class, background and border.


## More Filters is listed alphabetically

Forty-eight facets is a list you scan for a name, not one you read, so the
panel sorts them (designer, 2026-09-18).

A COPY is sorted for display. `config.moreFilters` keeps its own order, which
is provenance — the order the live screen declares its filters — and the added
set is looked up by name, so the sort changes nothing but the reading order.

Side effect worth knowing: the overflow default (Order Owner, the sixth filter
the live Simple Search shows) no longer heads the panel. It sits under O with
everything else.


## Catalogue Item uses the Multi Select Table

Designer, 2026-09-18: a flat checkbox list was the wrong widget. The live
picker is paged and letter-filtered with its own Catalogue ID / Payment Method
/ Zone sub-filters, so an item needs more than a name to tell two apart.

Now `type: 'multi-select-table'` — FilterDropdowns Type=Multi Select Table
(3039:5624), verified against the Figma screenshot: 640px card, four facet
chips (Name / Catalogue Group / Catalogue Item Code / Payment Method), a
Datatables body with Name / Catalogue ID / Zone and a row-link column, Apply.

TODO(backend:Listing): the four sub-filter chips are visual only.

**The table's facet chips are not bar filters.** They are FilterItems inside a
picker, and FilterBar's add-filter click was scoped to any
`.filter-bar__panel .filter-item` — so clicking "Name" in this card would have
put a Name filter on the bar. Scoped to `.filter-dropdowns--more` now.

**Values come from `data-row-value`**, read before the generic checkbox branch:
that branch looks for a `.checkbox__label-text`, which a table row does not
have, and would have come back empty.

Measured: two rows selected gives "Annual Membership, Quarterly Pass" and 47
matching orders; select-all ticks all six and returns the full 140.


## Catalogue Item picker: real data, working sub-filters, responsive

### Real data

Name and Catalogue ID are the REAL CatalogueItem table from Affino's own
affino.com instance — all 42 rows, supplied 2026-09-18. Affino's own store
rather than a client's, deliberately, since this is heading into a prototype.

**Catalogue ID is operator-entered free text**, not a composed string. The real
values are `CRZAF5001`, `1`, `444`, `Cat ID`, `glass-3`, `1243264364326` —
someone typed "Cat ID" into the field. Figma's `affino-ai-123-0-4` is an
invented shape and using it would have misrepresented the column. Duplicate
names are real and normal too: Glass v2…v6, "Affino Social" twice, one course
under both Zen-1 and Zen-2 — which is precisely why this picker is a table and
not a list of names.

The orders' `catalogueItem` values are drawn from this same catalogue, so
picking an item actually matches orders. They were mock names before, and the
filter found nothing.

**Zone is NOT real per row** and is flagged as such in the config. The picker
derives it through a five-table chain (item → SKC → article or media item →
section → channel → zone) that cannot be run from here; these are real zone
NAMES spread across the rows so the sub-filter has something to bite on.
Group and payment methods are invented — the picker matches them by name but no
membership data was available.

### Sub-filters

All four are **free text**, each a substring match. Two corrections this
carried, both of which I had guessed wrong:

- **"Name" is a text box, not an A–Z strip.** The underlying param is called
  `Letter`, which is only a variable name.
- **"Payment Method" here is a text box**, matching the method's name. It is
  NOT the Payment Method multi-select modal used from the Orders bar — a
  different lookup entirely. Same words, two different controls.

Each chip opens its own picker, the same gesture as a chip on the bar.
**A chosen row survives the sub-filters**: filtering after choosing must not
hide what you chose, which is what the live picker's second query is for.

Only **Name and Zone** carry a sort control; Catalogue ID is displayed but is
not a sort key.

### One thing NOT built, deliberately

**The live picker has no paging.** It runs 20 rows with an N+1 probe for "there
is more" — no offset, no cursor. Narrowing the sub-filters is the only
navigation there is. Our picker scrolls the whole 42 instead. Adding a pager
would show something the engine cannot currently do, so it is a design decision
rather than a fidelity detail — raised with Mark rather than assumed.

### Responsive

The card is `min(var(--ao-size-10), 100cqi)` and establishes its own container,
so the table responds to the CARD's width rather than the page's — what fits in
the card is a different question from what fits on screen. Zone drops below
520px, Catalogue ID below 380px; Name never drops, or the picker is a list of
codes. Measured inside the bar at 1700 / 1100 / 820 / 620px pages.


## A sub-filter does not close its picker

Applying a sub-filter narrows the table and leaves the sub-picker open.
Narrowing is an iteration — try a term, see what comes back, adjust — and
closing the control after each attempt makes the user re-open it to make the
next one. The result is behind it and updates live. It closes on a click
elsewhere in the card, like any picker.

The OUTER picker's Apply still closes, because that one commits.


## The column fit was measuring the wrong table

A Multi Select Table picker contains a `.datatables` of its own, and it lives
in the FILTER BAR — which comes first in the DOM. So
`root.querySelector('.datatables__body')` returned the PICKER's body the moment
a Catalogue Item chip existed, and `fitColumns` measured against it: 623px with
the picker open, 0 with it closed. The listing collapsed from nine columns to
six, with the slack pooling in whichever column could take it.

It only showed after the picker's Apply, because that is when `renderResults`
next runs — which made it look like Apply was filtering the main table when it
was not. The counts were right throughout; only the columns were wrong.

Every lookup now goes through `listingTable(root)`, anchored on
`[data-listing-body]` — the one thing only the listing's table has. The same
trap caught my own test script, which is a fair sign of how easy it is to hit.

Sibling of the `own()` fix in FilterDropdowns: once a component can appear
inside another instance of itself, a descendant query is no longer a safe way
to find "my" element.


## Contact Lists uses the Multi Select Table too

Designer, 2026-09-18. The second picker on this screen to become a table, and
it is worth saying why it is one, because the reason is not Catalogue Item's.
There, a name is ambiguous (Glass v2…v6, "Affino Social" twice) and the code
disambiguates it. Here the names are unique — but long, near-duplicate and
untidy, and a flat list of them cannot be read:

- "Think Tanks 2021", "Think Tanks 2021 - Messaging" and "Think Tank 2021 -
  Messaging - Attendees" are three different lists, and the third is *Tank*,
  singular.
- The three 2019 Innovation Briefing download lists differ only after 40
  characters.
- The longest name is 78 characters, so the Name column WRAPS. Truncating it
  would collapse exactly the rows a user is trying to tell apart.

### Real data

The whole `ContactList` table from Affino's own affino.com instance (Comrz),
read from `MultipleLookup.cfm`'s `ContactLists` case, lines 6128–6178. **Two
columns is the entire table there** — Name and Created. No owner, no member
count, no code column. The query joins nothing, so unlike Catalogue Item there
is no derived column standing in for something that cannot be run from here.

**71 of 72 lists.** Code 96 "Affino Team (2019) ID: 2" is `SystemYN = 1`, and
the query excludes system lists on BOTH branches of its union — auto-created
lists are never selectable. That is also the answer when a list exists in the
CRM but cannot be found in this picker.

**Names render verbatim, whitespace included.** "Prospects" carries three
trailing spaces and "Core50 170215" one; nothing trims them, so they sort and
match as typed. Trimming on render would make two distinct lists look like one.
Same rule for the double space in "Breakfast Briefing  Sept 2017" and the
"Donwloads" typo in code 87 — production data, not something to tidy.

Orders carry a `contactList` drawn from this same set, so picking a list
actually narrows the listing.

### Sub-filters: two, and one is a toggle

| Chip | Control | Matches |
|---|---|---|
| Name | free text | `Name LIKE '%…%'`, capped at 50 chars |
| My Contact Lists | **checkbox** | rows created by the current user |

The toggle is the first sub-filter in this system that is neither text nor a
list, so `subFilterRows` grew a boolean branch: ticked means "only rows where
this is true", not "match this value" — the generic equality branch would have
compared the row's field to the checkbox's own label text.

**The toggle's data is shaped like the real thing, and that is the point.**
Comrz has only three distinct creators across these 71 lists, split **54 / 14 /
3** (codes 23, 69 and 70 are the three). Which of the other 68 belongs to which
of the two big creators was not available, so that assignment is filler — the
proportions are what matter, and an even split would have flattered the
control. For the creator of 54 the toggle hides 17 rows and leaves a list that
still needs the Name box; for the creator of 3 it collapses the picker to
three. Nearly a no-op for the person most likely to press it, near-total for
everyone else — worth being able to see in the prototype rather than
discovering after it ships.

The legacy screen injects `label[for="MyContactLists1"]{display:none}` to hide
this checkbox's own label — a patch around a layout problem, not a design. Ours
is labelled properly.

### One deliberate divergence

The live query applies the Name condition to **both** branches of its union, so
searching by name there **hides lists you have already ticked**. That is the
opposite of the Catalogue Item picker, whose selected rows survive every
sub-filter (its second query carries none of them). Both readings were
re-checked against the source; the two pickers really do differ, and the
asymmetry looks accidental rather than designed.

This picker keeps the Catalogue Item behaviour: what you have chosen stays
visible while you look for the next one. Raised with Mark as "which is right?"
rather than reproducing either by default.

### Sorting is new — and it was silently breaking the listing

The live query is `ORDER BY "Select" DESC, "Created" DESC`, hardcoded, with **no
sort control on the screen at all**. Name and Created sort here, ascending on
the first click (a picker is a lookup, where A–Z is the useful start; the
listing starts descending because a date or a value is what you sort it by).
The default order is still the live one.

Wiring it up exposed a bug that had been sitting under Catalogue Item since it
was built. Its headers were rendered as `.datatables__sort` buttons with no
`data-sort` — decorative. But the listing's sort handler is bound to `root`,
and the picker is inside it, so a click on the picker's "Name" header read
`data-sort` as `null`, **cleared the listing's sort and re-rendered it**. Now
the picker's headers carry `data-picker-sort="<row field>"` and sort their own
table, and the listing's handler returns early for anything inside a
`.filter-dropdowns`.

Same shape as the `listingTable()` and `own()` fixes: a component that can
contain another instance of a component breaks every "find my element" query
that reaches downward.

### Columns are per-picker now

`PICKER_DROPPABLE` hard-coded Name / code / zone. A filter can now name its own
`tableColClasses`, and Contact Lists uses `--name` + `--date` — a date is the
one cell in this table that must not wrap, since a date broken over two lines
reads as two values.

### Measured

71 rows at Name/Created; sorting by Name puts the three 2019 briefing lists
first; "think" in the Name box returns exactly the four Think Tank(s) rows; the
My Contact Lists toggle returns 54 of 71; picking a row and applying puts it on
the chip and narrows the listing to its 2 orders, with the listing's own sort
still on Created.

### Not built, same as Catalogue Item

`iMaxRows = 20` with an N+1 probe and no offset — the live picker has no paging
at all. Nothing new to raise; it is the same design decision already with Mark.


## Rows open; the pencil edits

Designer, 2026-09-18. Two destinations per row, and they are different screens:
the row opens the order to **look at**, the pencil opens it to **change**.

### The edit icon is on every row now, and borderless

It was `btn btn--secondary btn--icon btn--xs` (Figma node 2926:3566) and
`mobileOnly` — so editing an order, a primary action on this screen, was
reachable only on a phone. It now renders at every width.

Borderless because of what sits next to it: the kebab is a bare icon, and a
bordered control beside a bare one reads as two different kinds of thing. The
pencil takes the kebab's treatment exactly — same 32px box, same radius, same
hover tint — so the two read as one set of row controls. Any change to one
belongs on both, which is why the CSS says so next to the rule.

The `--mobile` column class went with it. Nothing else was mobile-only, and a
class with no rules left behind is a trap for whoever sets `mobileOnly: true`
next and finds it does nothing.

### Anchors, not click handlers

Both are real `<a href>`s built by `ROUTE.view` / `ROUTE.edit`, and the
whole-row click just follows the row's own link. That is one code path instead
of two, and it is what makes the row keyboard-reachable: the order number is a
link, so Tab and Enter get to the same place the mouse does. Middle-click opens
a tab and hover shows the destination, neither of which a click handler gives
you.

The pencil therefore needs no `stopPropagation` of its own. The row handler
ignores any click that landed on `a, button, label, input, select, textarea`,
which covers the pencil, the select checkbox, the account chip and the kebab's
label in one rule — **a control inside a row owns its click; only the gaps
between them belong to the row**. It also bails when there is a text selection,
so selecting an order number does not navigate away from it.

TODO(backend:Listing) `listing-row-routes`: the hrefs are placeholders
(`#order/<orderNo>/view`, `#order/<orderNo>/edit`). Swapping the two `ROUTE`
functions is the whole change. Flagged in the manifest: **the pencil should not
render for a row the operator may not change** — that is a permission the
payload has to carry, not something the template can infer.

### A clickable row has to say so

Pointer plus a hover tint, reusing the tint the expanded row and the kebab hover
already use, so the table gains a state rather than a new colour. The paired
detail row is excluded — it is the expansion of the row above, not a target.

### Measured

At 1400px the table now shows 8 columns where it showed 7, still filling the
body exactly (955/955) with the same data columns — the pencil's 32px came out
of the slack, not out of a column. At 1000px the count is unchanged. Row click
→ `#order/100412/view`, pencil → `#order/100412/edit`, checkbox → neither.

### The pair, tightened — and a hover border

Designer, 2026-09-18, two refinements to the pencil/kebab pair:

**Gap.** Default cell padding put `--ao-spacing-5` on each side of the join —
32px between the two boxes and 48 between the glyphs, which read as two
unrelated controls at opposite ends of the row rather than a set. The edit
cell's right padding goes to 0 and the kebab cell's left padding to
`--ao-spacing-1`, leaving **4px between the boxes and 20px between the
glyphs**, with both 32px hit targets intact. The kebab keeps its right
padding — that one is the row's edge, not the gap.

**Hover border.** Both now draw the same line the table draws between its rows,
`1px solid var(--ao-border-secondary)`. The border is **reserved as transparent
at rest** rather than added on hover: with `box-sizing: border-box` the box
stays 32px either way, so nothing shifts by a pixel as the pointer crosses it.

Applied to the kebab as well as the pencil, at component level — they are one
set, and a bordered pencil beside an unbordered kebab would undo the reason the
pencil lost its border in the first place.

Measured light and dark: hover border resolves to exactly the row's own border
colour in both (`rgb(220,228,232)` / `rgb(51,65,85)`), box still 32×32.

**Harness note.** Both properties are transitioned, and **CSS transitions never
advance under `--virtual-time-budget`** — so a headless probe reads the
*starting* value and reports `rgba(0,0,0,0)` for a hover colour that is
perfectly correct in a real browser. Three probes chased a phantom before the
`*{transition:none}` injection showed the real value. Already in the repo's
headless notes; worth the reminder next to a hover rule.


## The kebab was revealing nothing

Reported 2026-09-21: opening a row's kebab showed an empty band.

The detail row was built from `col.tier > 1`. **`tier` was removed** when the
measured greedy fit replaced the tier steps, so the filter matched no column
and every detail row had been rendering empty ever since — silently, because an
empty `<dl>` still lays out as a band and looks like a styling problem rather
than a missing list.

The deeper mistake was deciding the list at RENDER time at all. What fits is a
function of the container's width, and that changes with no re-render — docking
the CC sidebar is enough. Any list baked in when the rows are built is wrong
the moment the fit moves.

So every labelled column now renders a `dt`/`dd` pair, and `syncRowDetail`
decides which are visible, reading the verdict off the HEAD cells:

| Head class | Meaning | In the kebab? |
|---|---|---|
| `--nofit` | no room at this width | **yes** — this is what the kebab is for |
| `--off` | switched off in Edit Columns | **no** — the user said they did not want it |

Reading the head rather than recomputing means the detail row cannot disagree
with the table it is explaining. It runs at the end of `fitColumns`, after the
correction loop, so it sees the fit that actually survived — and because every
path (render, Edit Columns, the ResizeObserver) ends in `fitColumns`, there is
one call site rather than three to keep in step.

Each pair is wrapped in a `display: contents` div so the two halves stay in the
list's own grid while the pair toggles as one thing. `[hidden]` in base.css
carries `!important`, so hiding still beats `display: contents`.

When nothing is missing — possible once enough columns are switched off — the
panel says so rather than opening empty. Hiding the kebab entirely would be the
alternative; it would shift the row's right edge as the width changes, which
seemed the worse trade.

Measured: at a 955px table, 5 data columns in the row and the other 15 in the
kebab; at 655px, 3 and 17. The two sets are complements at both widths, and
Account renders as its chip inside the detail list, not as flat text.

**Not verified headlessly:** the resize path. A ResizeObserver never fires for
an iframe resize under `--virtual-time-budget`, so the two widths above are two
separate loads. The RO handler calls `fitColumns`, which is the only thing
`syncRowDetail` depends on.


## The account chip vanished on a hovered row

Reported 2026-09-21, and a direct consequence of the row hover tint.

`.btn--tertiary:hover` out-specifies the chip's contextual border (0,2,0 vs
0,1,0) and sets `--ao-btn-tertiary-border-hover` — **transparent in every
mode**. So hovering the chip removed the only edge it had, and what it fell
back to was `rgb(242,244,245)` against a row tint of `rgb(243,246,247)`: one to
two per channel apart, in both Light and CC. No border, no fill contrast, no
chip. Dark was survivable (`rgb(71,85,105)` on `rgb(41,53,72)`) but is fixed
the same way.

The chip now holds `--ao-border-secondary` through hover and focus — the same
colour the edit icon and the kebab use, so all three row controls draw one
line.

### Scoped to clickable rows, not to Orders

Per the designer: this only applies where a row is a target. The scope is a new
`datatables--rows-clickable` modifier rather than `--orders`, because a row is
clickable when something wired it up, not because the table holds orders — and
the listing template is meant to serve ~400 screens.

**The class is added by the code that binds the row click**, not written into
the HTML. A datatable can then never advertise an affordance it does not have,
which is the failure mode a hand-applied class invites. Verified: the listing
carries the class and its rows read `cursor: pointer`; the Datatables component
demo carries neither.

### On verifying a `:hover` rule headlessly

You cannot hover in headless Chrome, and forcing the state with a class tests
your own class rather than the cascade. What settles it is enumerating every
`border-color` rule that matches the chip and ranking them: three rules match,
and `.datatables--rows-clickable .datatables__account-chip:hover` carries one
more class than `.btn--tertiary:hover`, so it wins. Worth knowing the
distinction — the earlier transition trap on this same pair of icons was a
measurement artefact, and this one would have been too.

### The panel flows into columns

Designer, 2026-09-21. One pair per line made 15 hidden columns a 425px scroll
for a row whose point is to be glanced at. The list is now
`repeat(auto-fill, minmax(var(--ao-size-3), 1fr))`.

**No container query, and no chosen breakpoints.** The grid counts the space
itself, so the panel is right at every width rather than at the three or four
someone picked. Measured: 5 columns at a 1155px table, 4 at 955, 2 at 619 and
555, 1 at 419 — and the panel drops from 425px to 253 at the common desktop
width. No horizontal overflow at any of them.

`auto-fill`, not `auto-fit`: auto-fit collapses empty tracks, so a row with a
single hidden column would stretch that one pair across the whole panel.

192px is the minimum a pair needs — an uppercase label like PAYMENT METHOD over
values such as "Awaiting Payment Confirmation". Below that the column COUNT
changes, never the legibility.

Two things the restructure needed:

- The pair is the grid item now, not `display: contents`, and the label sits
  **above** the value. Side by side, labels could only align within their own
  column and the panel would read as ragged.
- `align-self: center` on the `dt` had to be undone. It is correct in the base
  two-column grid — it centres the label against its value on the same row —
  but in a stacked pair the cross axis is horizontal, so the same declaration
  centred every label over its value. Caught in the screenshot, not the
  measurements, which is the argument for taking one.

Also `white-space: normal` on the list: the detail cell is a `<td>`, and
Table.css puts `nowrap` on every cell, which inherits straight in and would
push long values out of a 192px column.

Scoped to `--orders` rather than the component, since it changes the Whos
Online detail row's look too. Worth promoting to the component default once
the designer has seen it there.

**Tightened, 2026-09-21** — the choice was "line-height to xs" or "drop the
pair's 4px gap". Neither wholesale: the panel now mirrors the TABLE's own
rhythm, which is what it stands in for.

- **Label → `--ao-leading-xs` (16px), the same as `.table thead th`.** It was
  inheriting the CELL's 20px, which is loose for 12px uppercase, and that was
  the slack worth taking.
- **Value stays at `--ao-leading-sm` (20px), the same as `.table tbody td`.**
  16px on 14px text is a ratio of 1.14 — too tight for the wrapped lines a
  192px column produces from a catalogue item name, and the panel's whole
  argument is that long values stay readable.
- **The 4px gap went too**, on the designer's call after seeing it: the
  label's own 16px leading already separates it from its value, and the 12px
  row-gap between pairs is what does the grouping — so the gap inside a pair
  was only height. (I had argued to keep it as the binding signal; it is not
  needed once the label's leading is tight.)

The row-gap between pairs then went 12px → **16px** (`--ao-spacing-5`): with
nothing inside a pair, that gap is the only thing grouping a label with its
value, so it has to be unambiguous.

Panel 253px → 237px on the leading alone, 221px with the pair gap out, 233px
once the row-gap opened up; pair height 40px → 36px. Both leadings are now stated rather than inherited, so the pair
keeps its rhythm if the cell's line-height moves.

**Labels step down with the headers on mobile** (designer, 2026-09-21): the
detail `dt` takes `--ao-font-fixed-4xs` in the same `@container (max-width:
767px)` block that steps `.table thead th` down, so the two cannot drift.
They are the same labels — read from behind the kebab rather than across the
row — so a panel whose labels stayed 12px while the table's went to 11px would
read as two different kinds of heading. Measured 12/12 at a 955px table and
11/11 at 419px. Container query, not viewport, so it fires when the TABLE
narrows — the docked sidebar does that with no window resize.


## Mobile footer

See `Datatables.figma-notes.md` — the pager collapses to "Page 3 of 7" and the
count to "1–20 of 140" below a 767px container. The listing's own part is the
markup: "Showing" and "results" are wrapped in `.datatables__count-word` spans
so the container query can drop them, leaving the range and the total, which
are the sentence.


## A floor under the Customer column

Asked 2026-09-21, after the pencil column narrowed Customer by ~36px.

Customer is the only column that can grow, so auto table layout takes all its
slack from there. Measured with no floor: it sat at **124–163px at every
desktop width**, and the NAME truncated on **half the rows** — "Michael
Thompson" as "Michael Th…". The row's job is to identify a record; the role
line beneath can truncate, the name cannot.

`min-inline-size: var(--ao-size-3)` (192px) on the fluid column. 192 is what
the cell needs: 24px avatar + 12px gap + ~124px for the longest name here +
32px of cell padding. A floor, not a width — Customer still takes the slack
above it, up to its 240px preference.

### The cost, measured rather than assumed

Where the floor bites, the fit's correction loop drops the last column instead
of squeezing this one:

| Table width | Before | After |
|---|---|---|
| 740px | 5 cols, names truncating | 4 cols, none truncating |
| 940px | 5 cols, Customer 163 | 4 cols, Customer 240 |
| 1040px | 6 cols | 5 cols |
| 1240px | 7 cols | 6 cols |

Zero truncated names at every width afterwards, no horizontal scroll, and the
table still fills its body exactly — no dead space.

### An option that was tried and is worse

Making 192 the PREFERENCE as well as the floor keeps the same column counts but
pools the freed slack into the snug columns — Order Status reached 333px and
Account 270px — and 2 of 10 names still truncated, because zero truncation
needs about 240. Rejected: same cost, worse result.

### …and the floor comes off when the table is narrow

Reported 2026-09-21: the kebab disappeared at the tight end. The floor was the
cause — at a 390px viewport the table stood at 370px inside a 309px body and
pushed the kebab off the right-hand edge.

Removed below a **400px table**, not lowered: no fixed floor survives the
bottom of the range, since at 320px there are 61px left for Customer after the
other four columns.

**400px, deliberately not the 767px the other narrow rules use.** Measured, the
floor is safe down to a 419px table and only clips at 349 and below. Keyed to
767 the override also fired on a DESKTOP with the sidebar docked — a 1000px
window leaves a 555px table, narrow by container terms but with room to spare —
and names truncated there for nothing. The threshold belongs where the damage
starts, not where the mobile layout starts.

The trade inverts on a phone, which is what makes this the right call rather
than a compromise: wide, the name matters more than one more column; narrow,
the kebab is the only route to the other eighteen columns, and a truncated name
is still a name — the row is clickable either way.

| Viewport | Table | Kebab | Names truncating |
|---|---|---|---|
| 320 | 239 | **clipped** | 5/10 |
| 360 | 279 | visible | 5/10 |
| 390 | 309 | visible | 4/10 |
| 430 | 349 | visible | 0/10 |
| 500–1700 | 419–1255 | visible | 0/10 |

320px still clips, and cannot not: the table's min-content is 279px in a 239px
body, so it scrolls. That is the intrinsic minimum of five columns, not the
floor.

**The override is its own container block, immediately after the rule it
overrides.** A container query does NOT raise specificity, so written up with
the other narrow rules it tied with the floor and lost on source order — and
that failure is invisible: the measurements came back showing Customer still
at 192 with the rule apparently in force.


## Edit Columns is desktop-only

Designer, 2026-09-21. There is nothing for it to do on a phone: the fit is down
to the two columns that identify a row, everything else is already behind the
kebab, and the panel is a 240px drag-and-drop list — choosing and REORDERING
columns is a desktop task on a desktop-sized table. The toolbar keeps the
page-size control, which means something at any width.

### A deliberate `@media`, against the house rule

The first cut keyed this to the datatable's own container at 767px, like every
other narrow rule here. That was wrong for this one control, and the flag I
raised became the answer: with the SidebarMenu docked, a **1024px laptop leaves
a 557px table**, so the button vanished on a machine whose owner is perfectly
able to use it (designer, 2026-09-21).

The container asks *is there room*. This rule asks *what is the person working
on* — a device question, which CLAUDE.md §4a names as the one case a viewport
query is right for. A laptop keeps its column editor however the sidebar is
docked; a phone never has one.

`@media (max-width: 1023px)`. Measured: hidden at 390 / 768 / 1000 / 1023,
shown from 1024 up, and the 240px right-anchored panel sits inside the table at
every width above that — including the 581px table a docked 1024px laptop
produces.


## The pencil is off below a laptop — TEMPORARY

Designer, 2026-09-21, to look at: **it may come back**, and one `@media` block
in `Datatables.css` is the whole change.

The case for dropping it: it costs 48px on a 311px table, the row itself
already opens the record, and the kebab beside it is the only route to the
other eighteen columns.

It also bought back the one width that still overflowed. **At a 320px viewport
the table now fits its body** — 239px of table in a 239px body — where before
it was 279px and pushed the kebab off the edge. Every width from 320 up now
shows the kebab with zero dead space.

`@media (max-width: 1023px)`, the same floor as Edit Columns, because "mobile"
is a device and not a narrow table. Keyed to the table's own container this
would have gone missing on a 1024px laptop with the sidebar docked (a 579px
table) — the exact trap the Edit Columns rule had to be corrected for a few
minutes earlier.

### A structural column that hides no longer charges the budget

`fitColumns` treats the checkbox, pencil and kebab as structure and always adds
their width to what is used. A pencil hidden by a media query would still have
cost a real column its place at some width. It now checks the column's computed
display before charging for it — read back AFTER the measuring pass, which
forces every column visible.


## The empty state did not wrap

Reported 2026-09-21, on a phone and true on a narrow desktop column too: "No
orders match the filters you have applied…" ran as one line, ignored its own
320px cap and pushed the table wider than the page.

`white-space: nowrap` on every `.table` cell, inheriting into the div inside
the `colspan` cell. The description could not wrap, so its `max-width` was
never reached and the cell's min-content set the table's width. The third time
this inheritance has bitten in this template, after the row detail list and the
picker's table.

`white-space: normal` on `.cc-listing__empty`, and the description's cap became
`min(var(--ao-size-6), 100%)` — 320px is a MEASURE, not a floor, and 100% keeps
it inside a column narrower than that.

Measured at 360 / 393 / 700 / 1400: wraps at every width, stays centred, and
the table no longer exceeds its body. The description is 219px on a 279px table
and 320px on a 955px one.


## The picker pages, 20 at a time

Designer, 2026-09-21. 20 is the live picker's own `iMaxRows` — the one part of
its paging worth keeping, since it runs 20 with an N+1 probe and no offset, so
"there is more" is all it can say and narrowing the sub-filters is the only way
forward. This one can actually go there.

The pager is the DATATABLE's footer markup, which buys the listing's styling
and, for free, the collapse to "Page 3 of 4": that rule keys on the nearest
container, and inside this card that IS the card, so a 640px picker gets the
compact form without a second rule. It carries `data-picker-page`, not
`data-page`, so the listing's own pager handler cannot pick the clicks up.
With one page there is no pager at all — `:empty` hides the row.

### A selection has to survive paging

The bar reads a Multi Select Table by its CHECKED rows, so a row that scrolls
out of the DOM takes its selection with it. Rather than add a parallel store to
keep in step, **a selected row that is not on this page is rendered hidden** —
the selection is still the checked set, exactly as FilterBar expects, and
Apply needs no special case.

That also forced a second rule: once a row has been ticked, the card is the
source of truth for what is selected, not the chip's applied values. Without it
the first redraw after a tick — paging, sorting, a sub-filter — would read back
the applied set and silently undo the tick.

Page resets to 1 whenever the list changes underneath it: a sort, a sub-filter
applied, a sub-filter cleared. Page 3 of a different list is a different page.

Measured on Contact Lists (71 rows): 4 pages of 20, "1–20 of 71" beside
"Page 1 of 4"; a row ticked on page 1 survives to page 3 and applies correctly;
narrowing to "affino" gives 2 pages and resets to the first; clearing restores
4.


## localStorage, for the demo

TODO(backend:Listing) `listing-column-prefs` / `listing-default-filters`: saved
views and the column layout belong to the user and the server, and both are
already in the manifest. localStorage stands in so the prototype survives a
reload — a demo that forgets what you set up two clicks ago cannot be walked
through. Per browser, not per user, and not shared between devices.

One key per screen, `affino.listing.<screen>`, holding the saved views and the
column layout.

- **Every call is wrapped.** Storage throws in a private window and can be
  switched off entirely; a screen that will not render because it could not
  read a preference is a worse failure than one that forgets it.
- **Views are keyed by NAME**, not by the row element the in-memory map uses —
  an element does not survive a reload, and a name is what the user typed and
  what the endpoint will key on. Duplicate names collapse to one entry; the bar
  allows them, and last-saved-wins beats inventing a second identity scheme for
  a demo store.
- **Columns are restored before the first paint**, so the table is never drawn
  in one layout and rearranged into another.
- **A column added to the screen since the layout was saved still appears.**
  The stored order is applied first, then anything it does not mention — a
  stale preference that hid new data is exactly what makes people distrust
  saved layouts. Hidden keys that no longer exist are dropped on the way in.

### Two events the FilterBar had to start dispatching

The bar owns the view ROW; this screen owns what a row means. Deleting or
renaming was DOM-only, so the store would have kept views the bar no longer
showed. `filter-bar:delete-view` and `filter-bar:rename-view` now say so, and
`root.addSavedView(name)` puts a persisted view back — doing the icon and
row-menu wiring itself, because a caller that had to know about those would be
holding half the pattern.

Measured across a real reload: a hidden column and a saved view both come back,
selecting the restored view puts its filter back on the bar, and deleting it
empties the store.


# Articles — the second screen on this template

Built 2026-09-21. `Articles.html` + `listing-data-articles.js`; the template,
its CSS and its JS are the Orders ones untouched except for the two knobs
below. Adding a listing screen really is adding a config.

## What came from where

Read from the live `/control/articles` (ControlProfileCode 1097) two ways: the
CFML directly, and a second reading of the responsive controllers by
`claudemain-04`, which is the authority for the definitions because **Articles
is already a "cc2" screen** and declares them properly —
`c-article-definition.cfc :: getTableDefinition()` for columns and
`v-article-listing.cfc :: BuildFilters()` for filters.

| Real | Invented (flagged in the data file) |
|---|---|
| Column set + order, filter catalogue + order, enums, default sort | Section / Style / Zone / Channel **per row** |
| 50 rows: titles, publish dates, live flags, views, authors, IDs | — |
| The ten largest section NAMES and their counts | Which article sits in which |

The articles feed does not join section names and never exposes the
presentation style; per-zone and per-style counts need a GROUP BY the read
tools cannot run.

## Two things the live screen already has

Unlike Orders, Articles **already pages server-side against a real total**
(`row_number() OVER(…)`, not `SELECT TOP 500`) and **already has a working
Edit Columns with drag-reorder**. On this screen those are not new
capabilities the prototype proposes — they are existing ones it re-dresses.
Worth knowing before anyone repeats the Orders framing.

## Sorting: no whitelist, and that IS the finding

Orders gates `hs` to seven values. Articles has nothing equivalent — whatever
the client sends as `SOColumn` is wrapped in quotes and interpolated into the
`ORDER BY`, unvalidated. So every data column carries a `sort` token here,
which is fidelity rather than laxity. Default is `PublishStart DESC`.

## The five chips

The live screen's first FOUR in declaration order — Title, Zone, Channel,
Section — then **Presentation Style promoted from sixth** (designer,
2026-09-21). Multi-displayed, which sits fifth live, moves into More Filters.

Two control choices deliberately differ from the live screen, on the
distribution rather than on taste:

- **Section is a table picker.** 216 distinct sections across 3,570 articles,
  top ten holding 63% and the other 206 averaging 6.4 each. A select with 216
  options is the wrong control; the live screen opens a lookup for the same
  reason. The picker shows the article count beside the name, which is what
  tells two similar sections apart.
- **Creator is a multi-select, where the live screen uses a type-ahead.** 22
  distinct authors — at that size a list is legible and shows people the whole
  set. Same control family as Section, opposite verdict, and the distribution
  is what separates them.

`Articles Per Screen` is NOT a chip: it is the page-size control, which this
template already carries in the toolbar. Shipping both would be two controls
for one setting. Note the live screen disagrees with itself — the filter offers
10/20/50/100/300 and its DataTables `lengthMenu` offers 100/50/25/10; the
toolbar follows the filter's list, which is the one an operator sees.

## The two template knobs Articles needed

Both are per-screen, both default to the Orders behaviour, and both came from
a measurement rather than a preference.

**1. `truncate` — a cap without snug's sizing.** Title is FLUID: it takes the
slack the way Orders' Customer does. But it is free text, and one 84-character
title measured **436px** at max-content and ate two columns' worth of budget
on its own — the table showed two columns at 1400px. A column can now be snug,
truncating, or both. The cap is 240px (the fluid column's own preferred width,
so the two agree), dropping to 128 below a 560px table.

**2. `identityColumns`.** The fit always shows the leading columns even if they
do not fit, because a table of anonymous values is worse than one that
scrolls. Orders' two are an order number and a name, which fit a phone
together. Articles' two would be Title and Section — both long text — and
forcing both overflowed a 309px table by 31px, pushing the KEBAB off the edge:
the one control that reaches the other columns. Articles declares
`identityColumns: 1`.

## Measured

| Table width | Columns | Overflow |
|---|---|---|
| 1255 | 6 | 0 |
| 955 | 4 | 0 |
| 655 / 619 | 3 | 0 |
| 419 / 349 | 2 | 0 |
| 309 / 279 / 239 | 1 | 0 |

No dead space and the kebab visible at every width. Orders re-checked after
both knobs: unchanged at 1400 (4 columns) and 390 (2).

## Still Orders-classed in the markup

The datatable keeps `datatables--orders`. Every listing rule in
`Datatables.css` is scoped to it, so the class is doing double duty as "the
listing datatable Type". That is the right call today — Mark's instruction was
to use the Orders datatable — but the class wants renaming to something like
`--listing` the first time a second Type genuinely diverges.


## The listing table is fixed-layout now

Designer's call, 2026-09-21, after two bugs on Articles that were the same bug:
the Section column flickered between hidden and shown while resizing below
470px, and there was a wide band of empty space beside every title on a phone
(measured 121px at a 309px table).

Both came from one fact: under `table-layout: auto` a cell can always widen its
own column. Everything downstream followed from it —

1. An 84-character title demanded **436px** at max-content and left two
   columns on a 1400px screen.
2. The cap that stopped it then left the space, because the column is FLUID
   and takes the slack while the capped text cannot use it.
3. The cap was container-dependent, so the fit and the cap chased each other
   across a resize — the flicker.

**`table-layout: fixed` removes the cause.** Content can no longer affect a
column, so text ellipsises at whatever width the fit gave it. The measuring
pass still runs at `max-content` — that is where the fit learns what each
column WANTS — and only the render is fixed. Scoped to `--orders`, so the
Multi Select Table pickers keep auto layout; their widths are content-driven
by design.

### The fit now decides widths, not just visibility

`sizeColumns` writes an explicit width per visible column, reading the same
three roles the CSS used to express as behaviours:

| Role | Width |
|---|---|
| hug / structural | its measured natural |
| snug | its natural, capped at 224px so one long enumerated value cannot take half the table |
| fluid | everything left over, never below its 192px floor |

The rounding remainder goes to the fluid column, so the widths sum to the
table exactly. **"No dead space" used to be the browser's to keep; it is
arithmetic now** — which is the real cost of this change and the thing to
check first if a gap ever appears at the right-hand edge.

### Measured, both screens

| | 1255 | 955 | 655 | 619 | 419 | 359 | 309 | 239 |
|---|---|---|---|---|---|---|---|---|
| Articles cols | 7 | 4 | 4 | 3 | 1 | 1 | 1 | 1 |
| Title slack | 32 | 32 | 12 | 12 | 12 | 12 | 12 | 12 |

Slack is now cell padding and nothing else — the band is gone. No overflow at
any width. Orders re-checked: 4 columns at 955 and 2 at 309 as before, and 4
rather than 3 at 619, because a fixed column no longer has to leave room for
what its content might want.

The flicker is addressed by removing its cause rather than by damping it:
there is no container-dependent cap left to chase. That one is reasoned from
the mechanism rather than reproduced — a ResizeObserver never fires for an
iframe resize under a virtual time budget, so a resize sequence is not
something this harness can drive.

### One CSS edit that cost four rounds

Mid-way through, several measurements made no sense — a span reported
`display: inline` with the rule that sets `display: block` plainly present in
the file. The cause was **a single orphan `}`** left by a programmatic edit:
everything after it was dropped by the parser, so `.datatables__truncate` and
every rule below it silently did nothing. Two of the "failed" approaches
before it were probably fine.

`grep -c '{'` against `grep -c '}'` is a two-second check and would have caught
it immediately. Worth doing after any scripted CSS surgery.

### The fit was measuring its own output

Reported straight after the switch: resizing just removed columns, one after
another, and they never came back.

`sizeColumns` leaves an inline width on every `th`. `measureColumns` then read
those back as the columns' "natural" widths — **the pass was measuring its own
last output rather than the content**. Every re-fit during a drag therefore
started from a narrower table than the one before, shed another column, and
had no way to recover when the window widened again.

One line fixes it: clear the inline widths before the measuring pass. It has to
be there rather than at the end of `sizeColumns`, because the render between
the two passes is what the user is looking at.

**Tested for convergence and reversibility**, which is the property that was
missing — the same widths walked down and back up must give the same answers:

| Page | 1200 | 1000 | 800 | 600 | 500/400 | 600 | 800 | 1000 | 1200 |
|---|---|---|---|---|---|---|---|---|---|
| Articles | 6 | 5 | 5 | 3 | 3 | 3 | 5 | 5 | 6 |
| Orders | 6 | 5 | 5 | 3 | 2 | 3 | 5 | 5 | 6 |

Identical on the way back, no overflow at any step.

**The harness note that matters here:** a ResizeObserver does not fire under
`--virtual-time-budget`, so the resize path cannot be driven directly. The test
above stands in for it by resizing the page column and then clicking a sort
header, which re-renders and re-fits without changing the column set. Without
that substitution the probe showed the table simply overflowing by 508px and
looked like a different bug entirely.

### Second attempt: three things the first one got wrong

Reinstated 2026-09-21 after a rollback. The approach was right; the
implementation had three defects, each of which only shows once the widths are
ours to write.

**1. The measure looked only at the headers, so the controls were cropped.**
`--measuring` was added to the `th` and not to the body cells, so during the
pass the header row had all fourteen columns while the body rows had only the
eight that were not `--nofit`. A table lays out ONE column structure for both,
so the eight visible body cells were assigned to the first eight header slots:
the kebab's cell was measured under "Publish Start" and reported 155px, the
pencil's 96px, while their own empty headers reported 16 and 20. Under auto
layout the browser quietly corrected for it. Under fixed layout those numbers
are the column, and the select, pencil and kebab came out cropped.

The pass now shows the body cells too, and the measurement takes
`max(header, body cell)` — the header of a structural column is empty, so the
content is only ever in the body.

**2. Nothing clamped the sum.** Under fixed layout the table IS the sum of the
widths, so a few pixels over is not "slight overflow", it is a horizontal
scrollbar. Excess now comes off the fluid column first, down to its floor, then
off the snug columns from the right, which truncate anyway. Measured before:
13–18px over at three widths.

**3. The fluid floor stayed at 192px on a phone.** The CSS rule it replaced
lifted that floor below a 400px table; the JS did not, so at 239px the sum of
the minima exceeded the table by 88px and the kebab went over the edge — the
same control, lost the same way, for a different reason. `sizeColumns` now
mirrors the rule it replaced.

**Verified across both screens** — Articles and Orders, 320px to 1700px: no
cropping of the checkbox, pencil or kebab at any width; no overflow and no dead
space; the title's unused space is zero. And the property that was missing the
first time, convergence and reversibility:

| Page | 1200 | 1000 | 800 | 600 | 450 | 350 | 450 | 600 | 800 | 1000 | 1200 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Articles | 6 | 4 | 4 | 2 | 1 | 1 | 1 | 2 | 4 | 4 | 6 |
| Orders | 6 | 5 | 4 | 3 | 2 | 2 | 2 | 3 | 4 | 5 | 6 |

Symmetric both ways, no overflow at any step.

### Opening the kebab panel narrowed the table

Reported 2026-09-21, once resizing was working. Two causes, both worth fixing.

**The observer fired on HEIGHT.** A ResizeObserver reports any size change, and
a table's height changes constantly — opening a row's detail panel is the
obvious one. It now compares the width and returns early when only the height
moved: nothing about a taller table changes what fits across it, so the re-fit
was at best wasted work.

**And the measure counted the open panel.** A detail row is a single cell
spanning every column, so at `max-content` it hands its own width demand to all
of them — the pass was measuring the panel rather than the columns, and the
columns came back narrower than the table. Detail rows are now hidden for the
duration of the pass, which also covers anything else that re-fits while one is
open.

Either fix alone would have hidden the symptom; both are real, so both are in.
Measured on Articles and Orders at 1400 / 700 / 390: opening and closing the
panel leaves the column count and the table width untouched, and the resize
walk is still symmetric with the width guard in place.

**…and a third cause, below 1024 only.** The panel still shortened the row on
the narrow side. `colspan` declares how many column slots exist, and the detail
cell carried the FULL column count — so opening a panel brought every hidden
column back as a real slot, and under fixed layout each one took its assigned
width out of the table. Below 1024px, where the device rule hides the pencil,
that was a 44px gap at the end of every row. Above it the pencil is visible,
which is exactly why the bug lived on one side of that line.

The detail and empty-state cells now carry the count of columns actually
showing, read from the computed display rather than from the fit's own
bookkeeping: three separate things hide a column here — the fit, Edit Columns
and a media query — and only the browser knows about all three.

Measured on both screens at 1400 / 1024 / 900 / 700 / 500 / 390: the row fills
the table with a panel open at every one. Empty state still spans the table,
and the resize walk is still symmetric.


## Header actions, per screen

Designer, 2026-09-21: Articles gets the primary **Add** from the CCHeader
pattern's own actions cluster (CC Hybrid `4105:3640`) — plus icon, the word
Add, Primary/Base.

The listing header has been a bare title since Pass 1, which is what Figma's
listing frames draw, but the pattern has always carried the cluster. So this is
not a new element, it is the one the pattern already defines.

**Declared in the screen's config, not written into the page:**
`headerActions: [{ label: 'Add', icon: 'plus', variant: 'primary' }]`. The next
screen that needs one is a config entry like everything else here, and Orders —
which declares none — renders nothing.

**The pattern owns the responsive behaviour.** `.cc-header__actions` collapses
a text+icon button to a 32px icon-only square on a narrow header and hides
`__btn-label` to do it. Measured: 85×40 with the label at 1400px, 32×32 without
it at 700 and 390. Nothing to add for that.

TODO(backend:Listing) `listing-header-actions`: Add goes nowhere. It wants the
screen's "new record" route — the sibling of `listing-row-routes`, ideally in
the same payload — and the same permission caveat: an operator who may not
create should not be shown the button.


# Article Archive — the third screen on this template

Built 2026-09-22. `ArticleArchive.html` + `listing-data-article-archive.js`.
Three knobs were added to the template, all per-screen and all defaulting to
the Orders behaviour; the CSS was not touched at all.

## What came from where

`/control/article-archive` is ControlProfileCode **921**, under Content,
security code 213, template `/AfoWave/CC/ArchiveManagement.cfm`. The important
difference from Articles: **it is not a "cc2" screen.** `ResponsiveTemplatePath`
is empty, so there are no responsive controllers to read a definition out of and
the legacy CFML *is* the definition. Three files, read directly:

| File | Gives |
|---|---|
| `ArchiveManagement.cfm` | the filter catalogue — the `aCS` array |
| `ArchiveManagementDef.cfm` | the columns — the `CProperties` array, and `CMethods` |
| `ArchiveManagementQDef.cfm` | the two queries, the sort whitelist, the paging |

Real: the six columns and their order, all six filters with their control
types / option lists / defaults, the sort whitelist, the default sort, the
TOP 500 paging, the entity switch, the Presentation Style lists (63
StandardTemplates, 3 MediaTemplates) and the Section and Channel names.
Synthesised and flagged in the data file: rows 9+ of the Article set, and the
whole Media set.

## The five chips ARE the catalogue

Six filters are declared, and the sixth is not a filter. Order By is assigned
straight to the table's own sort parameter:

```cfml
if( Len(Trim(Form.Order)) AND NOT StructKeyExists(URL,"hs") ) url.hs = Form.Order;
```

So it ships as the sortable column headers this template already has — the same
call Articles made for Articles Per Screen, one setting and one control. The
house rule (the live screen's first five) therefore lands exactly on the
boundary here rather than cutting anything, and **More Filters is empty**.

That is a state neither sibling reaches, so the template now **hides the Add
Filters chip when the catalogue is empty**. A dashed chip that opens a panel
saying nothing is available is worse than no chip. Nothing was invented to fill
the panel, which was the alternative and would have put invention next to a
faithful catalogue.

## One chip reading another — `scopedBy`

"Filter by" (Section / Article / Channel, defaulting to Section+Article) is the
first control on this template that is **not a row filter**. It decides which
fields the Name term is matched against:

```cfml
AND ( 1 = 0
  <cfif ListContains(Form.FilterType,"Section")> OR "StandardSection"."Name" LIKE …
  <cfif ListContains(Form.FilterType,"Channel")> OR "Channel"."Name"         LIKE …
  <cfif ListContains(Form.FilterType,"Article")> OR "StandardItem"."Title"   LIKE …
)
```

A filter declares `scopedBy` (the chip to read) and `scopeFields` (that chip's
option names → row fields). The `1 = 0` is reproduced rather than smoothed
over: untick every box and a term matches **nothing**, instead of quietly
falling back to searching the title. Measured on the eight real rows:

| Name | Filter by | Rows |
|---|---|---|
| — | Section, Article | 8 |
| Temp | Section, Article | 2 |
| Temp | Section | 0 |
| Add | Channel | 8 |
| Add | *(none)* | 0 |

Chips can **open with a value** (`defaultValues`), seeded before the FilterBar
takes its save-view baseline so the screen does not offer to save the view it
opened on. Only **Type** uses it.

### The screen must not look filtered before anyone touches it

Designer, 2026-09-22. Both chips originally opened with the live screen's own
defaults — Section+Article and Article — and a screen that arrives already
filtered is wrong even when the values are right.

**Type keeps its default**, because Type is a mode rather than a filter: the
live screen always holds one, a radio cannot be cleared, and clearing it here
produces Articles and Media interleaved — a list the live screen has no way to
produce, on a table that shows no Type column to tell them apart.

**"Filter by" loses its visible default**, which costs nothing because it
narrows nothing; it only scopes the Name term. But it cannot simply be dropped,
or a fresh screen would find nothing the moment a term was typed. The fix is
that **unset and empty are different states**, which is what the live screen
does too:

| Scope chip | Means | Name term matches |
|---|---|---|
| no value, never touched | `<cfparam default="Section,Article">` | section + title |
| `['Channel']` | `ListContains(FilterType,"Channel")` | channel |
| `[]`, explicitly emptied | `AND (1 = 0 …)` | nothing |

So the default moved off the chip and onto the Name filter as `scopeDefault`.
Collapsing the two with a plain `|| []` is the bug this avoids. Measured: opens
on 8 with one chip filled; "Temp" untouched → 2; "Add" scoped to Channel → 8;
"Add" with the scope explicitly emptied → 0.

Note the Name chip is a plain **text** box, not the predictive Articles gives
its Title. Not a distribution call — a semantic one: the term hits up to three
different fields at once, and a type-ahead offering titles would hide the
section and channel matches the same term is finding.

## Type is an entity switch

The one thing this screen does that neither sibling does. Type=1 queries
`StandardItem`, Type=26 queries `MediaItem`, through two near-identical queries
with the same six columns. Both row sets ship and the chip picks between them.

The Media branch is worth showing because it looks nothing like the Article
one: names are raw filenames, sections are forum-media buckets, Publish End is
publish start **plus ten years**, and there are 3 presentation styles against
63. A column sized to one branch is not sized to the other.

**Known divergence:** live is a radio and always holds exactly one value; this
chip can be cleared, which shows both entities at once — a state the live screen
cannot reach.

## Sorting: there IS a whitelist here

Worth recording because Articles has none. `url.hs` goes through a `<cfswitch>`
with seven cases — Title, Alphabetical, Channel, Section, PresentationStyle,
CreatedBy, Chronological, PublishEnd — so the `sort` tokens are the whitelist,
not every column.

And the default is **PublishStart DESC on a column the screen never shows.**
The one date it does show is Publish End; the Date Range chip filters
PublishStart. The rows ship in PublishStart order and `sortRows` leaves an
unknown token alone, so the screen opens on an order no header can claim —
which is exactly what the live screen does.

## `rowKey` — and the Articles bug it uncovered

Row identity was hard-coded to `orderNo`. Articles has no such field, so every
Articles row had been shipping:

```html
<a class="datatables__row-edit" href="#order//edit" aria-label="Edit order ">
```

— twenty identical, empty controls for a screen reader, on a screen that has
been live in the demo since 2026-09-21. The screen now declares `rowKey`,
`routeNoun` (the URL slug) and `rowNoun` (what is spoken). Two nouns because
they are read by different things: Article Archive's slug is `archived-item`
and announcing "Edit archived-item 5361" puts a hyphen in the middle of a
spoken phrase. Articles was given `rowKey: 'articleId'` in the same pass.

## The eight real rows are the point

They are every `ArchivedYN = 1` item in the 200-row sample the read tools
allow — `client_db_table_sample` caps at 200 and takes no WHERE clause, so the
archive's own query cannot be run from here. They are not what a tidy archive
looks like, and that is why they lead the file:

- Every one is `Live = 0`. Archived content is unpublished content.
- Seven were created by UserCode 3, whose FirstName is **empty** and LastName is
  "Former Member". The query builds `FirstName + ' ' + LastName`, so the cell
  really renders with a **leading space**. Kept verbatim — trimming it here
  would hide exactly the kind of value a column has to survive.
- The titles are 'Golf VI', 'Um Bongo', 'Temp Review', 'Temp Test' and 'meh',
  and two are a record and its copy one second apart. The archive is where test
  content goes to sit.
- All eight share one section and one channel, both called "Add Review" — which
  is what makes the scope chip demonstrable, since the same term hits both.
- Their Presentation Style is 'Emojo Rated (Deprecated)'; 40 of the 63
  StandardTemplates on this instance carry "(Deprecated)" in the name.

A first theory — that the archive was the five sections named "…Archive"
(Branding, News, Quick Smart, Careers, Affino Features), 50 articles between
them — was **wrong**, and checking it rather than shipping it is the only
reason this file is not 50 rows of confidently mislabelled data. Those are
public archive *display* areas; not one of their articles is flagged archived.

## Three defects in the live screen, recorded not reproduced

1. **The total does not match the listing.** The count query runs
   `WHERE ArchivedYN = 1`, but the listing's own WHERE also admits the
   auto-archived branch — so on a site with more than 500 archived items the
   footer under-reports. It is also only run when exactly 500 come back.
2. **The Media branch may be unreachable.** Its second WHERE branch tests
   `ArchivedSectionCode > 0`, and every sampled MediaItem has that column NULL;
   `NULL > 0` is UNKNOWN in T-SQL. Zero of 200 sampled media items are archived
   either way.
3. **`Trim(Form.FilterTerm) GT 0`** is a numeric comparison against a string.
   It happens to behave for most terms because CF falls back to a string
   compare, but it is `Len()` that was meant.

## Not built, deliberately

The Date Range chip is the **Custom** from/to pair only. Live also offers five
presets (Any Time / Today / This Week / Last Week / This Month), and a preset
row is a control the FilterBar has no Figma variant for. The vocabulary is kept
in `ARCHIVE_DATE_PRESETS` and the gap carries a `TODO(backend:Listing)`.

## Measured

| Table width | Data columns | Overflow |
|---|---|---|
| 1155 | 7 | 0 |
| 955 | 5 | 0 |
| 755 | 4 | 0 |
| 619 / 555 | 3 | 0 |
| 479 / 399 / 375 | 2 | 0 |
| 309 / 239 | 1 | 0 |

Kebab visible at every width. Orders and Articles re-measured after all three
knobs and came back **byte-identical to HEAD** at 1400 and 390.

One measurement trap worth recording: a bare `querySelector('table')` in the
harness picked up a **hidden multi-select-table picker** on Articles, which
measures 0 and reads exactly like a broken fit. Scope the probe to
`[data-listing-head]`'s own table.


## Export is per screen, not part of the bar

Designer, 2026-09-22: **Articles and Article Archive have no Export.** Of the
three screens built, only Orders offers one, and the toolbar's actions vary
screen to screen.

So the split control is not a FilterBar feature that screens opt out of — it is
a per-screen action that a screen opts *in* to by carrying the markup. Removed
from `Articles.html` and `ArticleArchive.html` outright; `ListingScreen.html`
keeps it. Nothing else had to move: `.filter-bar__actions` is a plain flex row
with a gap and no positional selectors, as its own CSS comment already
promised, and no JS reads the export markup — `FilterBar.css` only styles it
when it is there. Verified headless: Orders' toolbar still reads Search ·
Export · kebab, the other two read Search · kebab, no gap left behind.

`listing-export` in the manifest and HANDOVER.md is now scoped to Orders.

### The kebab went the same way

Designer, 2026-09-22, right after Export and for the same reason: **only Orders
of the three needs it.** Removed from `Articles.html` and `ArticleArchive.html`.

What was in it is worth recording, because it is the clearest example of the
pattern this template keeps hitting. *Import orders* and *Generate Shipping
Labels* are not template chrome that drifted — they are **Figma content**,
drawn on the FilterBar's own frame, which was authored for the Orders listing.
`FilterBar.figma-notes.md` still records measuring "Generate Shipping Labels"
for width at Size=sm. Cloning the template carried them onto a screen full of
articles, and onto an archive of unpublished 2008 test content.

Article Archive was worse, and that one was this build's own doing: the import
was *relabelled* to "Import archived items" rather than questioned. That action
does not exist — `ArchiveManagementDef.cfm` declares
`CMethods = "list,change,viewonly"`, so there is no add and no import. A
plausible label is worse than an obviously wrong one, because it reads as
researched. Removed rather than relabelled a second time: what those screens
really offer has not been read, and until it has, nothing is the honest answer.

Nothing else had to move — `.filter-bar__actions` is a plain flex row with a
gap and no positional or `:last-child` selectors, so the two screens are left
with the desktop search field alone, collapsing to the search icon below the
container breakpoint. Measured at 1500 / 1000 / 700 / 390 on all three: no
overflow anywhere, and the **mobile search takeover still works end to end** at
390 with both its neighbours gone — icon → `--search` mode → exit.

### Three per-screen things found living in a shared place

Worth naming as a pattern rather than three incidents, because a fourth is
likely:

| What | Where it was | How it surfaced |
|---|---|---|
| Row identity (`orderNo`) | hard-coded in the renderer | blank aria-labels on every Articles row |
| Export | markup in the cloned template | designer spotted it on two screens |
| Kebab actions | Figma content on the shared FilterBar frame | designer spotted it on two screens |

The shape is always the same: something true of Orders sitting somewhere every
screen inherits. Worth a look before the fourth screen, not after.


# Media Items — the fourth screen on this template

Built 2026-09-22. `MediaItems.html` + `listing-data-media-items.js`. The first
screen that is not purely config: it adds two CELL renderers and their CSS,
because it is the first with a **thumbnail** and the first whose Type column is
a glyph rather than text.

## What came from where

`/control/media-items` is ControlProfileCode **461**, under Media, security
code 94, template `/AfcMediaLibrary/CC/MediaItems.cfm`. It is not a "cc2"
screen — and unlike all three siblings it does not use the generic
`ControlSearch` module either. It hand-rolls a three-row search form, so the
form markup *is* the filter catalogue.

| File | Gives |
|---|---|
| `MediaItems.cfm` | the 16-control search form |
| `MediaInbox.cfm` | the Listing layout's `CProperties`, `CMethods`, paging, sort |

Real: the six columns and their order, all sixteen filters with their control
types and option lists, the Media Type groupings, the three MediaTemplate
styles, the page sizes, the absence of header sorting, the default order, and
all 50 rows. Not real: the thumbnail **images**, and the Topics tagging.

## The thumbnail

`--ao-spacing-11` (64px) on desktop, `--ao-spacing-9` (48px) from mobile — the
designer's values, against the live screen's 60×60, which is off the spacing
scale in both directions. `@container`, and a max-width step rather than a
min-width one, because that is what every other responsive rule in
`Datatables.css` does; the value is the designer's, the direction is the
file's.

**Its header is blank**, because `CProperties[1][2]` is an empty string. That
is not cosmetic — the fit reads a label-less column as **structure**: always
drawn, always charged to the budget, never dropped. Which is exactly what a
thumbnail wants, and is also the reason for the next paragraph.

### `identityColumns: 1`, for a new reason

Because the thumbnail is structural, it is **not an identity column**, so
`identityColumns` starts counting at Title. Setting it to 2 therefore forced
Title *and Type* — measured, that overflowed a 239px table by **207px** and
pushed the kebab off the edge, the same failure that gave Articles its 1. With
1, Title is forced and Type becomes droppable.

Worth recording as the general shape: `identityColumns` counts LABELLED
columns. A screen whose leading column has no header gets one fewer than it
looks like it has.

### The image is the one thing that is not real

The live screen builds the thumbnail from `MediaItem.ImageThumb` through an
internal DAM path and no read available here returns a usable URL. The first
build put a tinted box there; the designer's call (2026-09-22) was to **show
real photographs instead** — a media library is browsed by eye, and a column of
identical grey boxes tests nothing about the one thing this screen is for.

**Lorem Picsum, because the repo already uses it.** The Orders avatars are
`https://picsum.photos/seed/<seed>/96`, so this follows the same host rather
than introducing a second one; Picsum serves real Unsplash photographs. The
seed is the **item code**, so each row gets a stable, distinct picture across
reloads — which matters here more than on most screens, because twelve of the
fifty rows are near-duplicate screenshots taken minutes apart and telling them
apart is exactly the thumbnail's job. Requested at 128 for a 64px box, so it
stays sharp on a 2x display.

**Photos go on image and video rows; audio and documents keep a glyph.** Not a
shortcut — it is the same conclusion the live screen reaches, whose
`MediaTypeAR` gives those families a format icon rather than a picture. A PDF
has no thumbnail to show.

`object-fit: cover`, not `contain`: the box is square and the sources are not,
and letterboxing fifty mixed aspect ratios turns an even column into a ragged
one. The background stays underneath as the loading and failure state. `alt` is
**empty on purpose** — the Title column sits immediately beside the image and
already names the item, so an alt would make a screen reader read every row's
name twice.

The seam for the real thing is `row.thumbUrl`: point it at the real asset and
nothing else changes. `TODO(backend:Listing) media-thumbnails`.

## Type: four glyphs instead of thirty

Live picks one of 30 bespoke 40×40 format icons out of a 49-slot array keyed on
`DocMimeTypeCode` — and **19 of those slots are empty strings**, so those rows
render nothing at all. This shows one of four Lucide family glyphs plus the
format in words (designer, 2026-09-22).

The families are not invented. `MediaInbox.cfm`'s own `<cfswitch>` already
groups the same mimetype codes into exactly Image / Video / Audio / Document
for the Media Type filter:

```
Image     4,5,14,44,50
Video     2,8,11,18,20,21,22,24,25,26,27,30,37,41,48
Audio     9,13,19,23
Document  15,16,17,29,33,34,40,42,45,46,47,49
```

So the column reads `image JPEG`, `file-text PDF`, `video MP4` — the family
from a grouping the screen already makes, the format from the mimetype.

## Title searches three fields

The live query LIKEs the term against `MediaItem.Name` **or**
`MediaFileItem.FileName`, and matches `MediaItemCode` outright when the term is
numeric. The filename is the one that matters: every display name in this
library is a tidied screenshot ("Screenshot 2023-09-01 at 11.15.17") while the
file underneath keeps the original.

`scopeFields` with **no** `scopedBy` is now a fixed multi-field text match —
the generalisation of the Article Archive mechanism, where a chip picked the
fields. Measured: a filename-only term finds its row, an item code finds its
row, a display-name term finds two.

## Sorting: the third different answer in four screens

| Screen | Sorting |
|---|---|
| Orders | `hs` whitelisted to seven values |
| Articles | no whitelist — anything sent is interpolated into the ORDER BY |
| Article Archive | whitelisted to seven `<cfswitch>` cases |
| Media Items | **none at all** — `headerSort = ""` |

So not one column here carries a `sort` token. The order is fixed at
`sOrderBy = "PublishStart"` DESC, and PublishStart is not one of the six
columns, so — as on Article Archive — the screen opens on an order no header
can claim.

## Two of sixteen are not filters

- **Media Per Screen** (`LimitBy`, 25/50/100/200/500) is the toolbar's page
  size. Same call as Articles' Articles Per Screen.
- **Layout** (`MediaLayOut`, Grid/Listing) is the view switch, and the Grid
  half is the next screen — a chip that swaps to a view that does not exist
  would be a dead control. Note **the live default is Grid**, not Listing; the
  URL this was built from forces `MediaLayOut=Listing`.
  `TODO(backend:Listing) media-layout-switch`.

## The fourth per-screen value found in a shared place

Page size is 25 here — the only one of the four not defaulting to 20 — and that
is how it surfaced that the toolbar's page-size **label** is static markup
reading `20`, updated only on change. Every screen so far happened to open on
20, so it never showed; Media Items rendered 25 rows under a control claiming
20. Now set from the config at init.

That makes four, and the pattern is worth acting on rather than re-discovering:

| What | Where it was living | How it surfaced |
|---|---|---|
| Row identity (`orderNo`) | hard-coded in the renderer | blank aria-labels on Articles |
| Export | markup in the cloned template | designer |
| Kebab actions | Figma content on the shared FilterBar frame | designer |
| Page-size label | static `20` in the shared markup | a screen that opens on 25 |

## Measured

| Table width | Data columns | Thumb | Overflow |
|---|---|---|---|
| 1155 | 7 | 64 | 0 |
| 955 | 5 | 64 | 0 |
| 755 | 5 | 48 | 0 |
| 619 | 4 | 48 | 0 |
| 555 / 479 | 3 | 48 | 0 |
| 399 / 309 / 239 | 2 | 48 | 0 |

Thumbnail present at every width, no overflow anywhere. Orders, Articles and
Article Archive all re-measured unchanged at 1400 and 390.

## Next: the Grid view

The other half of `MediaLayOut`. Live renders it through
`MediaLightbox.cfm` rather than `ListForm.cfm`, so it is a genuinely different
rendering of the same query and the same filter catalogue — not a column
variation. The filters, the page size and the row data built here are all
reusable as-is; what is new is the card and the layout switch.


## Spare width is shared, not dumped on the main column

Designer, 2026-09-22, across all four screens. Under fixed layout the fit gave
every column its measured width and then handed **all** the leftover to the
single fluid column. At a 555px Media Items table that produced a **331px
Title beside a 78px Type** — the title's own text ran out long before its
column did, so the row read as one wide column and then a huddle on the right.

`shareSpare()` now hands the surplus out in **equal shares** to the columns
that can use it, and the fluid column absorbs only what is left.

**Equal, not proportional.** Proportional shares keep the widest column widest,
which is the thing being complained about.

**`hug` columns stay out of it.** They are shrink-wrapped by role — a date, an
ID, a count — and their content is a fixed shape that gains nothing from more
room. Only the fluid column and the `snug` ones grow.

**Water-filling, because `snug` has a ceiling.** Everyone takes an equal slice;
anyone who reaches `SNUG_MAX` takes only what fits and drops out; the rest is
shared again among those still growing. At most one pass per column. The fluid
column has no ceiling, so there is always somewhere for the remainder to go —
which is what keeps the widths summing to the table exactly, with no gap at the
right-hand edge.

### The first attempt made the main column the narrowest

Worth recording because it looked right in the code and was obviously wrong on
screen. The fluid column's base was `FLUID_MIN` (192) while every other column
based on its measured natural width, so sharing equally *on top of that* left
Media Items with a **193px Title beside a 216px Section**. Equal shares are only
fair if everyone starts from the same kind of number.

The fluid column now bases on its natural width like everything else,
floored at `FLUID_MIN`. It still absorbs the rounding remainder and still gives
width back first when the table is over budget; only its starting point moved.

### Measured, before and after

| Screen / table | Before | After |
|---|---|---|
| Media Items @555 | Title 331 · Type 78 | Title 289 · Type 121 |
| Media Items @1155 | Title 283 · Type 92 · Section 192 · Created By 167 | Title 265 · Type 93 · Section 192 · Created By 176 |
| Orders @555 | Customer took the slack | Order No 81 · Customer 267 · Order Total 126 |
| Articles @555 | Title took the slack | Title 278 · Section 197 |

All four screens re-checked at 1600 / 1400 / 1200 / 1000 / 700 / 480 / 390 /
320: **no overflow, no right-edge gap, and the same column counts as before** —
the change moves width between columns, never changes how many survive.


# Media Items · Grid — the other half of MediaLayOut

Built 2026-09-22, from `/AfcMediaLibrary/CC/MediaLightbox.cfm`. Not a new
screen: it is the same query rendered differently, so it lives inside the same
`.datatables` block and shares the toolbar, the page size and the pager —
exactly as live does, where both layouts run through the same
`GetMediaItems` call and the same `BrowseListBar`.

`layouts: ['listing', 'grid']` in the config is what puts the switch in the
toolbar. The other three screens declare nothing and get no control.

The switch sits **last in the toolbar's actions cluster**, after Edit Columns.
It started before it, which meant that in grid view — where Edit Columns is
hidden, there being no columns — the switch slid **135px** sideways the moment
you pressed it, so the control you had just clicked was no longer under the
pointer (designer, 2026-09-22). Flush right, it does not move: measured 0px of
travel between the two views.

**Icons only when the column is narrow** (designer, 2026-09-22). The toolbar
has to hold a page-size control, a count and this; at a 338px column the two
labels are the first thing that can go without losing a function. The switch
drops 162px → 83px.

`@container`, matching every other responsive rule on this table — the question
is how much room the CONTENT COLUMN has, and a docked SidebarMenu takes that
away with no window resize. Note the threshold reads oddly against a
`getBoundingClientRect`: the labels are already gone at a 808px page, because a
container query measures the CONTENT box and the page's own padding and
scrollbar gutter put that at ~757.

The accessible name does not change with the labels. Each button carries an
`aria-label`, so hiding the span takes away the visible text and nothing else —
without it, two radios would go unnamed exactly when the icons are all there is.
The label wrapper is `.seg-control__btn-label`, a hook the component documents
but does not style; if a second screen needs the same collapse, that is when it
should become a real `--icon-only` variant of the component rather than a
second contextual override.

The switch is **SegmentedControl at `--sm`** (designer, 2026-09-22, pointing at
Figma `2699:2052`). That size did not exist in the component and was built for
this — see `SegmentedControl.figma-notes.md`, including three things flagged
back to Figma. 32px is also what the toolbar needed: it now matches the
page-size control and Edit Columns exactly, where the Default's 40 stood proud
of the row. Measured: all three controls h=32, same top.

**Now the Default size, 40px (designer, 2026-09-23).** Edit Columns and the
page-size select both went to base height (40), so the switch followed them to
SegmentedControl's Default rather than `--sm` — the three controls match again,
at 40 this time. `--sm` stays in the component; nothing else here uses it.

## What live actually draws, and what changed

A `<table class="gridtable">` of `<td width="140">` cells, wrapped every
`MEDIALIBRARYSLIDECOLUMNS` items — a per-client profile number, so the grid
does not respond to its container at all and a docked sidebar simply crops it.
Each cell holds **a thumbnail and nothing else.**

| Live | Here | Why |
|---|---|---|
| Thumbnail only; name, W×H, file size and type in a jQuery hover tooltip (`trailOn`) | Thumbnail + a caption block: name (13px semibold) over `format · created` (12px) | `sTempName` is computed AND truncated in the source, then never printed. A hover tooltip cannot be reached by keyboard or read by a screen reader, and 96,000 unlabelled thumbnails is not a library you can scan (designer) |
| Fixed 140px cell, profile-driven column count | `repeat(auto-fill, minmax(--ao-size-2, 1fr))` | CLAUDE.md §4a — it has to reflow with the content column, not the window. 160px against live's off-scale 140, so the name has room to be read |
| Permanent "Select all" above, permanent Move/Delete row below | One selection bar, shown only when something is ticked | Two pieces of chrome for a state that is usually empty |
| Checkbox / View Album / Slideshow / Edit revealed on `mouseenter` only | All four, revealed on hover, on **focus**, and unconditionally where there is **no hover at all** | A hover-only control is unreachable by keyboard AND by finger — see below |

## Selection is shared by both views

Designer's call. The live Grid has Select all and a Move/Delete action row; the
Listing's own row checkboxes render and do nothing at all. Two views of one
screen disagreeing about whether selection means anything is the bug, not a
feature.

`SELECTED` is module state next to `ROW_ID`, for the same reason: the CELL
renderers are pure functions of a row and cannot reach `config`. Ticking a row
in the table updates its grid card and vice versa, without a re-render — a full
re-render would lose scroll position mid-click. Measured: tick a table row →
the grid card for the same id comes back checked and card-selected; tick a
second from the grid → "2 items selected"; Clear → both views empty.

`TODO(backend:Listing) listing-bulk-actions` — Move and Delete are inert.

## The card's hover bar is FOUR controls, not two

Corrected 2026-09-22 after the designer pointed at the live screen: the first
build shipped a checkbox and a pencil, and `.MediaButtons` in
`MediaLightbox.cfm` actually holds a checkbox and **three** icons.

| Live icon | Action | Built as | Shown |
|---|---|---|---|
| `MediaLibraryAlbumViewIcon` | View Album — go to the section holding it | `folder-open` | always |
| `MEDIALIBRARYSLIDESHOWICON` | Slideshow — open it in the lightbox | `expand` | image rows only |
| `MediaLibraryEditIcon` | Edit Details | `pencil` | always |

All three are **Button at `btn--icon btn--xs`** (24×24, 12px icon) and
**tertiary**, both the designer's instruction (2026-09-22). The first build
used secondary on the reasoning that these sit on a photograph and need a
fill — which had it exactly backwards, and checking the resolved values rather
than reasoning from the names would have caught it:

| | `bg` base | `bg` cc-light | `bg` cc-dark |
|---|---|---|---|
| `btn--secondary` | `rgba(0,0,0,0)` | `rgba(0,0,0,0)` | `rgba(0,0,0,0)` |
| `btn--tertiary` | `rgba(0,0,0,0)` | `#e7edf0` | `#334155` |

So secondary was a bordered box with **no fill** over the picture. Tertiary is
solid under the CC brand, which is what these demos run as.

**One collision, flagged not fixed.** `--ao-btn-tertiary-bg` in cc-light is
`#e7edf0` — the *same value* as `--ao-surface-secondary`, which is the empty
box a non-image card shows. So on a PDF, ZIP or audio card the buttons are
invisible but for their `--ao-shadow-2xs` hairline. It reads perfectly over a
photograph and disappears over the ~10% of cards without one. Either the box
wants `--ao-surface-minimal` instead, or those buttons want a different type;
both are designer calls, so neither was taken unasked.

Live's own conditions are kept rather than showing three unconditionally.
Slideshow is `ImageYN`-gated there, so a PDF and a video each get two, not
three. View Album is gated to a *search result* — the item's section differing
from the one being browsed — which this prototype has no Browse mode to
express, so it shows always. Measured: image 3, document 2, video 2.

`TODO(backend:Listing) media-card-actions` — View Album and Slideshow go
nowhere; Edit shares the row route.

### Still not built

**The AI badge.** `AIGeneratedYN` is a real column and live floats an AI icon
top-right when it is set — but the 50 rows came from
`affino_list_media_items`, which does not return that field, so marking any of
them as AI-generated would be inventing data. Left out rather than guessed.

### A bug the reference screenshot caught, not the code

Every non-image card was drawing its family glyph in the **top-left corner**
instead of the middle. `.cc-grid__media` centres its own children, but the
glyph is a child of the LINK inside it, and the link was `display: block`. The
sizing rule missed it for the same reason — it used `>` against the media box,
so it matched nothing and the icon was 24px only because that is Lucide's
default. The link now centres its contents and the rule is a descendant one.
Measured after: the glyph's centre is 0,0 from the box's centre.

## The caption is one block, not two siblings

Designer, 2026-09-22. Name and meta were siblings of the picture, so the card's
single `gap` spaced all three equally and the two text lines read as two
separate things rather than one caption. They now sit in `.cc-grid__text` with
their own tighter gap — `--ao-spacing-1` (4px) inside, against the card's
`--ao-spacing-3` (8px) between picture and text. Both steps on the scale, not
numbers picked to look right, and the caption's gap is deliberately half the
card's so the two lines read as one block rather than as two more children.

Name is **13px semibold** (`--ao-font-fixed-2xs` / `--ao-font-semibold`) over
12px regular meta, so the pair has a hierarchy of its own.

`min-inline-size: 0` on the wrapper, because a flex child's automatic minimum
is its content: without it the longest name would set the column's width
instead of truncating to it. Verified rather than assumed — a 340px name in a
192px box still reports `scrollWidth > clientWidth`, so the ellipsis survived
the extra wrapper. Measured: media→text 8px, name→meta 4px.

## Reveal-on-hover is a bet that the device has a pointer

Caught by the designer, 2026-09-22, and it was a real hole rather than a rough
edge. The card's checkbox and pencil sat at `opacity: 0` until `:hover`, and the
picture is covered by the anchor that opens the item — so on a phone the first
tap navigates away and there is no second one. **Nothing in the grid could be
selected on a touch device**, which also put the selection bar and its
Move/Delete permanently out of reach there. `:focus-within` rescues the
keyboard; it does nothing for a finger.

```css
@media (hover: none), (pointer: coarse) {
  .cc-grid__select,
  .cc-grid__edit { opacity: 1; }
}
```

**An input-capability query, not a width breakpoint** — this is not a question
about size. A narrow desktop window still has a pointer and reveal-on-hover is
right there; a tablet at 1100px does not and it is wrong. CLAUDE.md §4a names
device capability as the one case a viewport-level `@media` is actually for,
and a container query cannot ask this question at all.

Verified by emulating the capability rather than assuming the rule works:
with a pointer, `(hover: none)` is false and both controls rest at opacity 0;
under `--touch-events=enabled --blink-settings=primaryHoverType=1`,
`(hover: none)` is true and both rest at opacity 1.

The Listing view was already fine: its row pencil is `display: inline-flex`
at all times and only its colour changes on hover.

## Two things caught by measuring

**`.datatables__body` is not unique.** Every multi-select-table picker renders
its own `<div class="datatables"><div class="datatables__body">`
(`ListingScreen.js` ~line 531), so `.cc-listing[data-layout="grid"]
.datatables__body { display: none }` hid the **Channel and Section pickers'
tables** whenever the screen was in grid view — a control that silently stops
working in one of two views. Child combinators fix it. `listingTable()` already
carries a comment about being caught by exactly this trap; the CSS needed the
same care.

**`--ao-surface-brand-contrast` does not exist.** The Apr 2026 rename took every
`-contrast` brand and status surface to `-soft`, and the focus-ring examples
still quoting the old name are stale. The selection bar uses
`--ao-surface-brand-soft`, which is defined per theme (`#d9f2f2` light,
`#043840` dark) so the bar reads in both.

### And one that was NOT a bug

Reading `borderTopColor` after flipping `data-theme` returned the **light**
value in both themes, which looked like a dark-mode failure. It is the headless
transition freeze: `.cc-grid__media` transitions `border-color`, and under
`--virtual-time-budget` a transition never advances, so the computed value
stays at the start colour forever. With `transition: none` injected first, dark
resolves to `#334155` correctly. The token itself flipped all along — reading
the *token* and reading the *element* disagreed, and the token was right.

## Measured

| Content column | Cards per row | h-overflow |
|---|---|---|
| 1155 | 6 | 0 |
| 755 | 4 | 0 |
| 555 | 3 | 0 |
| 428 / 399 | 2 | 0 |
| 309 | 1 | 0 |

Both views verified switching back and forth: the table hides and the grid
shows and vice versa, Edit Columns hides in grid (there are no columns), and
the Section picker still opens with its 17 rows while in grid view. The other
three screens re-measured at six widths — identical column counts, no overflow,
no right-edge gap.


# The selection bar, shared by all four screens

Built 2026-09-22. One bar, one selection model, and the **actions are per-screen
config** (`bulkActions`) read from each live screen's own declaration — because
they are not the same shape, and two of the four disagree about whether
selection means anything at all.

## Where it goes, and why not the footer

The designer asked whether bulk actions belong beneath the datatable (which is
where live puts them) or folded into the footer. Neither: a dedicated bar
between the toolbar and the table.

- **The Media Items grid has no table footer**, so a footer-based pattern
  cannot serve both views of one screen.
- **The footer has a permanent job** — count and pagination. Selection is
  transient, so the footer would change height as rows are ticked.
- **Scope confusion.** "Delete" a few pixels from "next page" invites the
  question of whether it applies to the page or the selection.
- **It crowds.** Orders' three selects plus a verb, in a bar that already holds
  a count and a pager, wrap below ~900px.
- And live's own placement puts the response at the far end of a 500-row table
  from the **select-all checkbox that starts it**.

## What each screen actually declares

| Screen | Bulk actions | Source |
|---|---|---|
| **Orders** | three selects — *Change Status* · *Add to List* · *Archive* | `OrderProcessings.cfm`, the `sShowCustomButtons` savecontent |
| **Articles** | one select — Copy · Move · Make Live · Make Not Live · Delete | `v-article-listing.cfc` line 1: `this.CMethods = "copy,move,delete,listmakelive,listmakenotlive"` |
| **Media Items** | one select — Move · Delete | `MediaLightbox.cfm`: `variables.directAction = "move,delete"` |
| **Article Archive** | **none** | `ArchiveManagementDef.cfm`: `CMethods = "list,change,viewonly"` |

### Selects and an Apply, not rows of buttons

The first cut rendered verbs as buttons — five of them on Articles — and that
was wrong twice over (designer, 2026-09-22). It wrapped to four rows on a
phone, and a row of five equal-weight buttons gives no clue that Delete is not
Copy. One select costs a single tap to open and reads the same at every width:
Articles' bar went from **173px to 93px** at a 338px column.

It is also what live does. `directAction` renders as a select of verbs beside
an **Action** submit; Orders simply adds two more selects alongside it. So the
uniform shape — *n* selects plus one commit button — is the live model, not a
departure from it.

**Apply is disabled until something is chosen.** The entire point of a commit
button is that the destructive step is deliberate; one that is always live is
just a second click. And a single Apply can carry every set select at once,
which is what live's one submit does — change status *and* add to a list *and*
archive in one request.

**The label repeats as the first menu row**, which is how the live selects work
(`<option value="">Change Status</option>` heads each one). Picking it again is
how you unset, and that is the only way back to "nothing chosen" once a value
is showing.

### Select all lives in the table header

Designer, 2026-09-22. The `select` column's header cell carries the box, with
**no visible label** — the column is a checkbox column and the header is a
checkbox; the name is on the input for a screen reader. It ticks every row on
the **current page**, which is what a header checkbox means in a paged table,
and unticks itself the moment any row is unticked.

A screen with no bulk actions has no select column, so this cannot appear
anywhere selection would lead nowhere: Orders, Articles and Media Items have
one; Article Archive does not.

**No indeterminate state.** A partially selected page shows the header box
unchecked. Checkbox has no Figma variant for a dash glyph and inventing one is
not this change's to make — flagged rather than faked.

**`data-listing-select-all`, not `data-select-all`.** FilterDropdowns already
owns that name for the multi-select-table pickers' own header box, so the first
cut had ticking the Section picker's select-all also tick every row in the
table behind it. The lookups are scoped to `[data-listing-head]` for the same
reason. Verified both ways: the header box ticks 20/20 table rows and none of
the picker's; the picker's ticks its own 11 and leaves the table at 0.

> **Third time a non-unique hook has bitten this template** — after
> `.datatables__body` (every multi-select-table picker renders its own) and
> `orderNo` (row identity hard-coded in a shared renderer). The pattern is a
> name that reads as specific inside one component and is not, once two
> components share a DOM. Check a hook is free before reusing it, and scope the
> lookup even when it looks unambiguous.

### The bar's actions take their own line on a narrow column

Designer, 2026-09-22. They were wrapping under the count but keeping
`margin-inline-start: auto`, so the select hung off to the right with a ragged
gap beneath "2 items selected" — two half-rows reading as one broken one.
Below the container's 767px the cluster gets `flex-basis: 100%` and loses the
auto margin, so the break is deliberate and the row starts where the count
does. Measured on all three: right-aligned and inline at 1600, left-aligned on
its own line from ~1200 down, no table overflow at any width.

And it becomes a **two-column grid** down there rather than a wrapping flex row
(designer, 2026-09-22). Orders' three selects plus Apply made a 3-then-1 row
that left a half-empty last line; a grid pairs them 2×2, and Articles' single
select plus Apply gets one even row. `minmax(0, 1fr)` rather than `1fr`, so a
long option label cannot push a column past its share — and the selects' 160px
cap comes off, because in a grid cell it would leave the control short of its
own column.

The bar's inline padding also tightens from `--ao-spacing-5` to
`--ao-spacing-4` below the breakpoint, matching the narrower gutters the rest
of the table uses there; block padding is unchanged. Measured: 8/16 above,
8/12 below.

**Clearing the selection resets the selects.** Leaving "Delete" sitting in a
select after the rows it applied to have gone is an accident waiting for the
next tick.

Orders' option lists are real too: the sixteen statuses it already had, the
`OrderList` table's own rows, and `variables.ArchiveOptions` (line 600) =
`["Archive","Unarchive"]`. Twelve of the twenty order lists are called "Cats
list" — kept, because an operator picking from that menu is exactly why a list
picker needs more than a name, and a tidied demo hides it.

### The bar sticks under the CC header

Designer, 2026-09-23. Select-all lives in the table head, so ticking a row far
down the page produced a bar that had already scrolled away above you — the
actions existed and could not be reached without scrolling back up. The bar is
now `position: sticky` and pins to the underside of the CC header while any
part of the table is still on screen; scroll past the table's end and it goes
with it rather than floating over the page. It works in the Media Items grid
view too, since the grid sits inside the same `.datatables`.

- **`.datatables` had to become `overflow: clip`.** With `hidden` it was a
  scroll container, the sticky stuck to it, and it never scrolls — nothing
  moved. `clip` clips the rounded corners identically and creates no scroll
  container. `hidden` is kept first as a fallback. See Datatables' notes.
- **The offset is NEGATIVE — the page's own top padding.** A sticky is inset by
  its scroller's padding, so `top: 0` pinned it 24px below the header with rows
  showing through the gap (measured). `-spacing-6`, and `-spacing-4` below a
  768px viewport, mirroring `.cc-control__page`'s padding on the same viewport
  `@media`. Keep the two in step.
- **`--ao-shadow-sm` only while pinned** (designer's choice over a border-only
  version). CSS cannot tell a stuck sticky from a resting one, so
  `watchSelectionStuck` in ListingScreen.js compares the bar's top with the
  scroller's edge on scroll, on a scroller resize and whenever the bar is shown
  or hidden, and toggles `.cc-listing__selection--stuck`.
- **z-index 1** — above the rows (no row control sets one), below any open
  dropdown or select panel (10/11).

Measured in headless Chrome at 1400 and 600 wide: pinned exactly on the
scroller's edge (0.0px), `--stuck` set while pinned, cleared at the top of the
page, and `elementFromPoint` at the bar's centre lands inside the bar.

**The rows hold still when the bar appears or goes.** The bar is in flow above
the table, so showing it pushes everything below down by its height (49px at
1400, 133px at 600 where it wraps). Chrome's CSS scroll anchoring already
absorbs that; `holdScrollAcross` in ListingScreen.js covers browsers that do
not anchor, by measuring how far the content below the bar actually moved and
scrolling by the same amount — so it never double-corrects. It only acts when
the bar's slot is above the viewport; with the table's top on screen the bar
appearing in place is the intended reveal. Measured with `overflow-anchor:
none` forced: 49px without it, 0 with it, on tick and on Clear, at both widths.

**A probe trap worth keeping.** A first measurement reported a 49px jump in
Chrome. It was the hidden checkbox INPUT being measured: it is absolutely
positioned and sat 427px below its own row, so its rect does not follow the
row. Measure the `tr`, never the visually hidden input.

### The table header sticks too

Designer, 2026-09-23. The column header pins under the CC header — or, with
rows ticked, directly under the pinned selection bar — so the column names and
Select-all stay in view while scrolling a long page.

- **`.datatables__body` is `overflow-x: clip` on the listing** (Datatables
  keeps `auto` everywhere else). `auto` made the body a scroll container and a
  sticky header inside it stuck to the body, which never scrolls vertically.
  Safe only because the column fit keeps the table inside its body: measured
  on all three listing screens at 320, 390, 600, 768, 1024, 1280, 1600 and
  1920 — horizontal overflow 0 in all 24. A column set that could overflow
  would now be clipped, not scroll; revisit this first if that changes.
- **Sticky on the `th` cells, with the line and shadow drawn by `th::after`.**
  With `border-collapse: collapse` the table paints the cell border, so it
  stays behind when the cell moves, and `box-shadow` does not apply to cells in
  that model. While stuck, a pseudo-element the full height of each cell draws
  the header's line (`--ao-datatable-table-border`) and casts `--ao-shadow-sm`.
  Each overhangs its neighbours by spacing-4 and is clip-pathed back to its own
  cell, top and sides, so only the shadow below shows and the pieces tile into
  one edge with no notch at the column seams.
- **The shadow first never appeared** ("we need a shadow"). The state rule
  `.cc-listing__head--stuck th::after` scored (0,1,2) against the base rule's
  (0,2,2) and always lost, so opacity stayed 0 with the class set. Now
  `.cc-listing [data-listing-head].cc-listing__head--stuck th::after`. Verified
  both ways: opacity 1 with the fix, 0 with only the old selector restored.
  Note for probing: a pseudo-element's transition is not stopped by an inline
  `transition: none` on its element, and transitions never advance under
  headless virtual time — inject `*::after { transition: none !important }`.
- **The offset clears the bar**, whose height is 49px, 133px when it wraps, or
  0 with nothing ticked — measured into `--cc-listing-bar-h` on the listing
  root, synchronously when the bar shows or hides and on any resize of it.
- **One shadow, at the bottom of the stack.** Header stuck → the header has it
  and the bar drops its own; the bar takes it back if the header leaves first.
- **z-index:** bar 2, header 1, so the bar's select menus open over the pinned
  header (hit-tested) and rows scroll under both.

Measured at 1400 and 600: header 0.0px from the edge with nothing ticked;
bar at 0 and header exactly one bar-height below (49 / 133) when ticked;
rows still 0px on tick; nothing stuck at the top of the page. Screenshots
checked in light and dark.

### Sticky on every listing screen — verified per screen

2026-09-23. No per-screen work was needed: all four pages load the shared
ListingScreen.css / .js and carry `.cc-listing`, `[data-listing-head]` and
`[data-listing-selection]`, so the sticky bar and header came with the shared
code. Measured in headless Chrome rather than assumed:

| Screen | Header, nothing ticked | Row ticked | Rows move on tick |
|---|---|---|---|
| Orders, 1400 / 600 | 0.0px, shadow on | bar 0, header +49 / +133 | 0px |
| Articles, 1400 / 600 | 0.0px, shadow on | bar 0, header +49 / +93 | 0px |
| Media Items list, 1400 / 600 | 0.0px, shadow on | bar 0, header +49 / +93 | 0px |
| Media Items grid, 1400 | no header in grid | bar pins at 0 with its shadow | cards 0px |
| Article Archive, 1400 × 420 | 0.0px, shadow on | no selection on this screen | — |

Nothing is pinned at the top of the page on any screen. Article Archive has 16
rows, so an 800px-tall window cannot scroll far enough to pin anything; it was
measured in a 420px-tall one. **A new listing screen gets this for free only if
it keeps those three hooks and the `.cc-control__page` scroller** — see the
backend handover (`docs/listing-screens-handover.md`).

### Every screen gets a record link — `link: true`

2026-09-23, found while writing the backend handover. Only Orders had a way into
a record: its `order` cell renders the `[data-row-link]` anchor that the
whole-row click follows. Articles, Article Archive and Media Items had no such
column, so their rows did nothing when clicked and offered no keyboard route —
yet still got the pointer cursor and hover tint, because the class was added
unconditionally. Measured: 0 row links, `cursor: pointer`, on all three.

- **`link: true` on a column** wraps its content in the same anchor
  (`a.datatables__record-link[data-row-link]`, `ROUTE.view` href, marker
  `listing-row-routes`). Set on **Title** on all three screens — each one's
  identity column, as the order number is on Orders. It goes inside the
  truncate span, so long titles still clip with an ellipsis. Text-like cells
  only: an anchor must not wrap a chip (a button) or another link. The detail
  row does not repeat it.
- **`datatables--rows-clickable` is now added only when the screen declares a
  record link** (`type: 'order'` or `link: true`). A screen without one gets
  rows that do not look clickable — the "never advertise an affordance" rule,
  now enforced rather than assumed.
- Styled with the order link: the cell's own colour (Datatables.css). **Since
  2026-09-23: semibold, to match ORDER NO, and no underline at all** — the row
  click already advertises the link (designer). Focus keeps the global outline.

Verified in headless Chrome: one link per row on all four screens (20 / 20 /
8 / 25); clicking a non-control part of a row opens that row's record at 1400
and 390 wide; titles still clip (11 of 20 at 390, 9 of 20 at 1400) with the
link inline inside the ellipsis span; link colour equals the cell's.

### Checkbox filters match by `mode`, not by label text

2026-09-23, found while writing the backend handover. The bar reports a
ticked checkbox by its LABEL ("Only first-time buyers"), and `matches()` fell
through to the exact-match branch, comparing that sentence to the row field —
which no row even carried. Reproduced through the UI: Articles, add
Multi-displayed, tick, Apply → 20 rows to 0. All 14 checkbox filters on the
three screens had the same fault.

- **`mode` on every checkbox filter**, read off the live label's wording:
  `only` (keep rows where the field is true), `exclude` (drop them), `include`
  (those rows are hidden until ticked), `display` (changes what is shown, not
  which rows — filters nothing). A missing mode filters nothing rather than
  emptying the table.
- **`include` acts while unticked**, in `applyFilters`, whether or not its chip
  is on the bar — "Include archived content" means archived rows are not in the
  listing until asked for. It is the listing's baseline, so it does not mark
  the result as filtered. Articles and Media Items therefore open on 44 of 50.
- **Booleans read by `flagAt`**, not `valueAt` (whose `String()` makes `false`
  the truthy "false"). Absent reads as false.
- **Demo data** (designer's choice: mock values on every screen): fixed-interval
  booleans in each data file, flagged `TODO(backend:Listing)
  listing-checkbox-fields`. Media Items' 50 real rows keep their real values;
  only the flags are mock, and `hasOriginal` is set on images only. Orders'
  `zeroValue` is derived from the total — false for every row, since the lowest
  is 9.95. The Exclude Subscriptions field is now `isSubscription` (the row
  fact), not `excludeSubs` (the filter's verb).

Verified through the UI (add from Add Filters, tick, Apply), every count equal
to the value computed from the data: Orders Invoice Sent 93, Store Credits 20,
First Time Buyer 35, Exclude Subscriptions 112, Zero Value and the three
display options 140; Articles Multi-displayed 9, Archived Content 44 → 50;
Media My Media 17, Show Original 10, Archive Content 44 → 50, Outdated 8.
The chip's × restores the prior count and re-hides included rows.

### `identityColumns` is read everywhere, not just by the fit

2026-09-23, found while writing the backend handover. Four places protect the
columns that identify a row, and only the fit's first pass read
`identityColumns`; the other three hard-coded 2 — the Edit Columns lock
(`i < 2`), the drag-unhide (`slice(0, 2)`) and the fit's correction loop
(`seen > 2`). So on the three one-identity screens the SECOND column (Section,
Channel, Type) could not be switched off in Edit Columns and could never be
dropped when the table came out a few pixels over.

All four now read `identityCount(config)` (`identityColumns`, default 2).
Verified: Orders locks order number + customer; Articles, Article Archive and
Media Items lock Title only, and unticking their second column removes it from
the table. No horizontal overflow at 320–1920 on the three screens (24 of 24).
The correction loop itself was not triggered directly — it only runs when a
fit lands a few pixels over.

### Articles' Title type-ahead gets its titles

2026-09-23, found while writing the backend handover. Title is deliberately a
TYPE-AHEAD on Articles (Predictive Text Options — contrast Article Archive's
plain text Name box, noted above), but it shipped with no `options`: nothing to
narrow, nothing to pick, and FilterBar reads a predictive panel's value from
the picked row, so a typed title never became a value.

- **Options are the article titles, derived from the rows** (unique,
  alphabetised) in `listing-data-articles.js` — not invented. Marked
  `listing-default-filters`: a real type-ahead should query per keystroke.
- **Pick-list matching now trims both sides.** FilterBar reads a picked option
  from its rendered text, which it trims, while real data keeps stray
  leading/trailing spaces verbatim; untrimmed, a pick for such a record would
  match nothing. None of the 50 Articles titles has edge spaces — this is for
  the real feeds.

Verified through the UI: 50 suggestions; typing "api" shows 3; picking one and
Apply → 44 to 1 row, that article. Orders' Customer type-ahead unaffected:
"mar" → 2 suggestions, Maria Mellor → 140 to 14.

### Copying a view copies its filters

2026-09-23, found while writing the backend handover. The Views menu's Copy
added and selected a "Copy of X" row but told nobody, so this screen had no
snapshot for it: selecting the copy restored the unfiltered baseline, and the
copy was never stored.

FilterBar now dispatches `filter-bar:copy-view { from, to, source, view }`
before it selects the copy (see FilterBar's notes), and this screen's handler
clones the source's snapshot — or the baseline, for a shipped view — onto the
copy and persists it under the copy's name. Deep-cloned, so editing the copy
cannot rewrite the original. Names are unique ("Copy of X (2)"), since stored
views are keyed by name.

Verified on Orders: First Time Buyer saved as "Buyers" (35 rows) → All Orders
(140) → Copy of Buyers shows 35 (the bug showed 140) → a second copy is "Copy of
Buyers (2)" → Copy of All Orders shows 140 → all stored with their filter
values → after a reload all six views are present and Copy of Buyers restores
35. Independence of an edited copy follows from the clone; not separately
exercised.

### Numbers stay left-aligned in the demo — right alignment is a build-only direction

2026-09-23. Markus (CEO) has asked for all prices and number formats to be
right-aligned in the production datatables. The designer disagrees, so the demo
is deliberately left as designed: **every column left-aligned**. Articles' Views,
the one column that carried `table__cell--right`, has had it removed. The
direction is recorded for the build team in `docs/listing-screens-handover.md`
§8, marked as build-only, with the note that the template must also pass the
alignment to the `<th>` for it to work. Do not "fix" the demo's alignment to
match the handover.

## Article Archive loses its checkbox column

It has nothing a selection could be **for**. So no bar, and the template drops
the `select` column with it — a checkbox that can lead nowhere is precisely the
dead control this bar exists to end, and the same complaint that started the
whole exercise (the Listing view's checkboxes doing nothing while the Grid's
did something). One column fewer at every width; re-measured, no overflow.

## Details worth keeping

- **Clear sits with the count, not among the actions.** It dismisses a state
  rather than doing something to the rows, and on Articles' five-verb bar it
  was stranding itself on a second line.
- **`white-space: nowrap` on the count** — "2 items selected" was wrapping to
  two lines and making the bar taller than the row it describes.
- **The whole BAR wraps, not just the actions inside it.** With only the inner
  row wrapping, the count and Clear held their line and the three 160px selects
  had nowhere to go — 34px of overflow at a 309px table, which dragged the
  datatable wider than its column. The selects' 160px is a **cap, not a floor**
  (`flex: 0 1` + `min-inline-size: 0`), so they give way on a phone.
- **`flex: 1 1 auto` on the action cluster**, not the default `0 1 auto`. A
  wrapping flex container that is itself a flex item sizes to its min-content,
  so the moment the selects became shrinkable the cluster collapsed to ~341px
  and wrapped to two rows *at 1600*, where it had been one. Caught by
  re-measuring the wide end after fixing the narrow one.
- Measured, both bars: one row to ~1200, then 2, then 3 at 390 and 4 for
  Articles' five verbs at 320. No overflow at any width.
- **Select.js needs no re-init.** It binds one delegated click listener at the
  document, so a select rendered into the bar after load works — verified by
  opening one and picking from it, not assumed.
- **Background is `--ao-datatable-table-expanded-bg`** (designer), not a brand
  wash: the bar is a *state of the table*, the same way an expanded row is, and
  should read as the table reacting rather than a notice pasted over it.
  Themed — `#f3f6f7` cc, `#293548` cc-dark.

`TODO(backend:Listing) listing-bulk-actions` — nothing is wired. Live pairs
Orders' three selects with an Action submit; here each applies on pick, one
step instead of two for the same outcome.

## Settings — "When columns don't fit" (2026-09-29, code-first)
Designed by Luismi's team on the v3 listing screens (Hub TASK-492924, relayed by Shaz); built here
code-first at Mark's direction, then **added to Figma 2026-09-29** (Listings page `3644:125909`):
  a **Settings** button (Button Secondary sm + `Icon/24px/Settings`) after Edit Columns in all 14
  desktop listing frames, the two grouped in an `Actions` frame (gap `spacing/3` = `.datatables__actions`);
  and a new state frame **Settings Dropdown** `3914:145849` with the open panel `3914:146835` (Dropdown
  chrome — `surface/primary`, `border/secondary`, `radius-md`, `shadow/md`, padding `spacing/4`, width
  `size/4` — label + two DS **Radio Button** `2030:1622` instances, Expanding row checked). Mobile frames
  untouched (Settings is hidden below 1024). The Horizontal-scroll state itself is not drawn yet.
- **Settings** button after Edit Columns: `btn btn--secondary dropdown__trigger`, Lucide `settings`
  + visible label. Dropdown panel `dropdown__panel--settings`, right-anchored, 240px. Hidden below a
  1024 viewport and in grid layout, exactly like Edit Columns.
- Panel: `dropdown__label` "When columns don't fit" (padding-left 0, padding-bottom `--ao-spacing-3` in this panel — designer amend 2026-09-29) + a `radiogroup` of the DS **Radio** component,
  `name="cc-listing-overflow"`: **Expanding row** (`fit`, default — the adaptive fit + kebab detail)
  and **Horizontal scroll** (`scroll`).
- **Horizontal scroll** (`[data-listing][data-overflow="scroll"]`, set by JS only while in force):
  no fit — every switched-on column at its natural width (snug keeps its cap), table as wide as
  their sum, `.datatables__body { overflow-x: auto }`. The header does **not** stick (a sideways
  scroller becomes the sticky's scroll container — agreed trade-off). The empty state pins to the
  visible area (`--cc-listing-view-w`). **The kebab column is hidden** (designer, 2026-09-29): with
  every column shown the row detail has nothing to reveal — this also settles Luismi's open
  "pin the kebab?" question. Below 1024 / in grid the expanding-row fit always applies.
- Persistence: `columns.scroll` in the stored layout; part of each saved view's snapshot and of the
  column signature, so switching raises **Save view** and opening a view restores its mode.
- Verified headless (Articles, 1280): fit 7 cols → scroll 13 cols (1847 table in an 875 body),
  kebab hidden, header static; reload restores; 900 viewport forces fit; switching back restores
  sticky + clip; empty state flush to the visible edges before/after scrolling; Media Items grid
  hides Settings. (The 12px clipped overflow in fit mode pre-dates this change.)

## Order totals panel — code-first proposal (2026-10-02)

`.cc-listing__totals` (Orders demo only) replaces the live one-line "Paid Orders Inc Tax: Order
Total – £47,618.25 / $1,000.00 / €2,115.00 / Payment Total – £1,774.95 / €705.00" strip the
backend team added. **No Figma frame yet.** Two **StatCard Xl** tiles (a new variant, the designer's chosen compact "v2"; see
StatCard figma-notes): Order total (lagoon solid, `receipt-pound-sterling`; blue until 2026-10-02) and Payments received
(jade solid, `badge-pound-sterling`; both soft until the designer's 2026-10-02 switch to solid). GBP is the headline value; other currencies sit in the
ruled breakdown beside it. Grid gap `--ao-spacing-4` (= `.cc-listing` gap); 2 columns, 1 at `cs-page`
≤ 767px. Backend marker `listing-orders-totals` (HANDOVER.md).


**Shadow + full-width (designer, 2026-10-02):** the top-level cards (FilterBar, totals tiles,
Datatables) carry `--ao-shadow-2xs`, and none in the full-width template. In full width the totals
become a **flush strip**: no outer card or radius, padding `spacing-4` × `spacing-5` (sides match the
FilterBar rows), a `border-secondary` rule between the tiles and one beneath. Below 768px the strip
stacks, the divider turns horizontal and padding drops to `spacing-3`. Code-first, with no Figma
frame yet.

**Card border (2026-10-02):** the FilterBar and Datatables cards' OUTER edges use `--ao-border-card`
(`border/card`), overridden here. Their inner dividers keep their own tokens. The totals tiles get it here too, because
StatCard's own default is `border/secondary`. Full width's flush bottom rules are unchanged.

---

# Long Running Queries — the fifth screen (TASK-470994, 2026-10-05)

`/control/long-running-queries` (ControlProfileCode 2172, menu **Custom**) for Lynx / Luismi,
labelled `no-design`. Classic: `/AcuSystem/CC/LongQueryLog.cfm` + `LongQueryLog.js` +
`/AcuSystem/cfc/LongQueryLog.cfc` on affino.com. A log of slow and large-result queries that
**every** Affino instance writes to one shared table (`CF_LongQuery`, ComrzExtensions2 Postgres),
so the screen exists only on affino.com.

The task asked to "confirm whether it lists rows before treating it as design-free". It does: an
AJAX jqGrid, two views, eight filters. That is this template, so it stays no-design. It is
config plus one page file. Mark approved the scope (2026-10-05): listing only (the
`LongQueryLogDetail.cfm` row detail is not built), the FilterBar, Top 5 as a compact table, both
deletes in the header kebab with confirms.

## Files

| File | What |
|---|---|
| `LongQueries.html` | The page, cloned from MediaItems.html: breadcrumb Custom › Long Running Queries, header kebab, Top 5 card, Individual / Grouped switch, confirm modal |
| `listing-data-long-queries.js` | Two configs (`long-queries`, `long-queries-grouped`), the eight filters, generated rows |
| `LongQueries.js` | Runs before ListingScreen.js: picks the view from `?View=`, seeds chips from classic's GET params; then the Top 5 and the deletes |
| `LongQueries.css` | Top 5 card, start-truncated paths, confirm text. All values borrowed, no new tokens |

## Composition

| Part | From |
|---|---|
| Shell, FilterBar, Datatables, pager, Edit Columns, Settings | The Listing template, unchanged |
| View switch | SegmentedControl, where Media Items has Listing / Grid. **Navigates** (`?View=grouped`, classic's parameter): each view is a different query and column set. Carries Website / Client ID / DataSource / Date Frame / Min Exec Time / Type across, dropping Template (as classic's tab links do) |
| Top 5 slowest queries | A second Datatables `--orders` block + Table + Select `--sm`, between the FilterBar and the grid (classic's order). Auto table layout (Contract Analysis's override). Individual view only, as classic |
| Type / User Type | Badge, base size. Slow `warning`, Large `info`, Both `danger`; Guest `success`, Logged In `info` (classic's amber / blue / red / green / blue) |
| Delete filtered / Delete all | Header kebab (CC header rule), `dropdown-item--warning`, then Modal `--sm` with Button `--alert`. Confirm states the count. Toast `--danger --color` after |

## What the template gained (all opt-in; the other four screens are unchanged)

| Addition | Why |
|---|---|
| `badge` cell (`col.badges` maps value → tone) | First listing with status words in a column |
| `path` cell (value in an LTR `<bdi>`) | So a screen can truncate a path from the START with `direction: rtl` and keep the characters in order |
| `config.rowHref(row)` | Grouped's record link is the Individual view filtered to that Template:Line, not a record |
| `filter.match(row, values)` | Date Frame's buckets overlap (Today is in Last 7 Days); Min Exec Time is "at least" |
| `col.sortKey` | "1,234ms" is not a number to the sort; sort on the milliseconds |
| `listing:results` event | Page parts that follow the filters (the Top 5) |
| `listingScreen.matched()` | The unpaged rows the filters pass, for the mock Delete filtered |
| Search covers `path` and `badge` columns | So the toolbar search finds a template or a type |

## Decisions that differ from classic

- **Column order.** Column order is the fit's priority order. Classic's Individual order (Date,
  Website, Client ID, User, Type, Exec Time, Template:Line) dropped Template:Line into the kebab
  first, even at 1440. Now it's Date, Template:Line, Exec Time, Type, Website, Client ID, User.
  Grouped's (Template:Line, User Type, Website, Client ID, Avg, Max, Count, Latest) dropped Avg
  Exec Time at 820, and that's the column the view sorts by. Now it's Template:Line, Avg, Max,
  Count, User Type, Website, Client ID, Latest. **Designer call to confirm.**
- **Two identity columns on Individual** (Date + Template:Line), so a phone shows which query, not
  just a timestamp. At 390 Template:Line gets about 90px ("…ox.cfm:188"). It's tight but it reads.
  Grouped keeps one (Template:Line).
- **Template:Line truncates from the start** in the grid and the Top 5: the file and line are the
  value. The full path is in the title.
- **The details icon column is gone.** Date is the record link and the whole row clicks through.
- **Row shading by age is dropped.** Classic greys rows 1, 2, 3 and 4+ days old. The Date column
  and the Date Frame filter already carry age.
- **No number alignment.** Listing demos stay left-aligned (see the listing-number-alignment rule).
- **The confirm states the count.** Classic used `window.confirm()` with no number.
- **Top 5 timeframes.** This Week / This Month are read as rolling 7 / 30 days. Calendar periods
  are possible; the backend should confirm.

## Real vs mock

Real: both column sets, every filter and option list, the defaults (Date Frame Last 7 Days, 50 per
page, Individual Date ↓, Grouped Avg Exec Time ↓), both sort whitelists, the value formats, the
Guest rule (`AppUser` empty or ending "(2)"), the empty text "No entries found for this
timeframe.", and the "Filtered by Website: …, Client: …, DS: …" line. **Mock:** every row. The
table is unreachable from here, so there are 260 generated rows with real template paths and client
names, dated relative to today. Grouped rows are aggregated from them, so both views agree.

## Measured (headless, 2026-10-05)

- Individual opens at 118 rows with Date Frame = Last 7 Days. Website = www.affino.com → 20, and
  the Top 5 scope reads "Filtered by Website: www.affino.com". Exec Time sorts numerically.
- Delete filtered: the confirm reads "Delete 20", the grid shows 0, the toast reads "20 long query
  entries deleted", and clearing the filter shows 98.
- `?View=grouped&Website=www.thestage.co.uk&DateFilter=0` → Grouped is active, Website seeded, Date
  Frame cleared, 15 groups, Top 5 hidden. The drill-down lands on Individual with Template +
  Website + Client ID seeded → 3 rows.
- 390: grid shows Date + Template:Line; Top 5 shows #, Template:Line, Avg and fits (309/309). The
  grid body is 12px wider than its box at 390, the **same on Orders**, so that's existing template
  behaviour and not this screen.
- Dark mode checked at 1440.

Backend markers: `long-queries-rows`, `long-queries-grouped-filters`, `long-queries-top5`,
`long-queries-delete`, `long-queries-detail` (HANDOVER.md § Surface: ListingScreen).

---

# Topic Manager (code-first, 2026-10-20, Hub TASK-571925)

`TopicManager.html` + `listing-data-topics.js`: v1's `/control/taxonomy-manager-screen` (ControlProfile 850,
`AfoTaxonomyMgr/CC/TaxonomyManager.cfm`, right 190) on this template. No Figma frame; designed in code with Mark.
Spec for the tree: `src/cc/patterns/TopicTree/TopicTree.figma-notes.md`. Build notes for Cat:
`docs/topic-manager-handover.md`.

## Composition

| Part | From |
|---|---|
| Shell, header, Add, FilterBar, Datatables card, Edit Columns, Settings | this template, unchanged |
| Hierarchy / List switch | SegmentedControl, as Media Items' Listing / Grid; Hierarchy first (v1's default tab) |
| Hierarchy | **TopicTree** (new pattern, a name-only site tree) beside a **FactPanel** for the selected topic, in `.cc-listing__tree` (grid: tree, size-7 panel, spacing-5 gap; sticky panel; stacks at `cs-page` ≤1023px like the record screens). A first pass as a tree-table with count columns was rejected as too heavy (Mark, 2026-10-20) |
| List | the template's table: v1's List CProperties, 8 shown, the 9 "le2" counts off by default |
| Back (v1 `origin`) | the breadcrumb: Content › Topic Lists › Affino Taxonomy › Topics |
| Topic / Parent / A–Z | three chips: Topic (v1's 1-char = starts-with rule), Parent, Starts with |

## What the template gained (all opt-in)

- `layouts` may name any layout; `?layout=` accepts any declared one (was `listing|grid`).
- `renderLayout(root, { rows, filtered })` — a screen's own rendering of the filtered, unpaged result.
- `defaultHiddenColumns` — shipped switched off, still in Edit Columns.
- In `data-layout="hierarchy"` the page-size meta and footer hide (the tree is not paged) and the toolbar's
  actions hold right, so the switch stays under the pointer in both views.
- The empty state says the screen's noun. It said "orders" on every screen.

## Measured (Chrome, 2026-10-20)

- 1400 and 390 wide, dark and light: no horizontal overflow; at 390 the panel stacks under the tree and selecting a topic scrolls it into view.
- Search "image" draws the same result in both views; the tree shows 4 muted ancestors on the path to Images.
- Switch position identical in Hierarchy and List.

## Hideable panels (designer, 2026-12-18; code-first)

The two Orders totals panels (StatCard Xl) each end their head with a "…" menu (Button Tertiary sm icon +
Dropdown, `.cc-listing__panel-menu`) holding **Hide panel**, as the Marketing Dashboard's cards do. The page
header gets the same kebab as the Marketing Dashboard: a **Hidden panels** label listing each hidden panel to
show it again, a divider, then **Reset layout**, which shows them all. With one panel hidden the other takes
the full row; with both hidden the totals row goes. Hidden panels are saved per viewer and screen
(localStorage `cc-listing-hidden:orders`; `TODO(backend:Listing) listing-panel-visibility`). Any panel marked
`data-hideable-panel` with an `aria-labelledby` title gets the behaviour from `ListingScreen.js`.
