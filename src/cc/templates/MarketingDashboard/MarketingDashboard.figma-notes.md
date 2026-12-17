# MarketingDashboard (CC) — Figma Notes

A marketing dashboard for the Control Centre, requested by Mark on 2026-12-17: Flowbite's
[marketing dashboard](https://flowbite.com/application-ui/demo/homepages/marketing/) with its sections
kept as they are, in our components and tokens.

## Figma Node

**None.** Built on the Live Dashboard: cards, card titles, the table card and the full-width treatment
come from `../LiveDashboard/LiveDashboard.css`, linked before `MarketingDashboard.css`. The shell is
ControlScreen's, unchanged, so this screen sets no page background or padding of its own.
Breadcrumb: Zone Selector › Analysis › Marketing Dashboard.

## Sections

| Section | Built from |
|---|---|
| Overview | MetricStrip, three Chart.js area charts with View as table, SplitBar |
| Website performance | StatGrid, concentric rings (Chart.js) |
| Website traffic | Pie (Chart.js), info tip (Tooltip), actions menu (Dropdown) |
| Ask Affino AI | ActionCard with its description line; opens the assistant with the question filled in |
| Users by time of day | Heatmap |
| Referrers | Checkbox device filter, ring (Chart.js), Datatables with DatatablesFit |
| Sessions by countries | GeoMap, Datatables with DatatablesFit |
| Operating systems | Half ring (Chart.js) |
| Top pages | Datatables with DatatablesFit, Export to CSV |

Period pickers are Dropdown + DropdownItem, with two Input (sm) date fields for a custom period.

## Where it differs from Flowbite

- Figures that disagreed now agree: the device headings match their bar, and the referrer ring adds up to
  its table. Two repeated stat labels were renamed.
- A rising bounce rate is red. Pounds, not dollars.
- Values are written in the legend, not on the slices: white text on lagoon is too faint.
- The rings had no labels. They show progress to target (confirmed by Mark, 2026-12-17).
- Flowbite's "Windows" card is titled "Operating systems" (Mark, 2026-12-17).
- The overview has a title. The heatmap has day labels, a colour key and one period picker, not two.

## Colour

Fixed series order: lagoon, purple, orange-radix, violet-radix, pink. It passes the colour-blind check in
light and dark. Orange (light) and purple (dark) are just under 3:1 on the card, so every value is also
text. Single-measure charts, the heatmap and the map are lagoon only.

## Layout

| Property | Token | From |
|---|---|---|
| Card gap | `--ao-spacing-5`; `--ao-spacing-4` in full width | Live Dashboard |
| Trend chart height | `--ao-size-2` | no source: first used here |
| Ring and pie height | `--ao-size-4` minimum | no source: first used here |
| Half ring height | `--ao-size-3` minimum | no source: first used here |

Two separate columns. The right one is shorter, so its ring and half ring grow until both end level.
Below 1023 (`cs-page`) it is one column. Below 767 the trend charts stack. Below 479 the period button sits
under the card title. Tables drop columns into the kebab row as they narrow.

## Reorderable cards (designer, 2026-12-17; code-first)

The seven cards in the two columns can be dragged by their heads into either column, as the record
sidebar's FactPanels are. Overview and Top pages stay full width and move as whole rows, above or below
the two columns (which move together as one block) and each other; Top pages is dragged by its table
toolbar. Controls in a head never start a drag. While dragging, the page box scrolls itself near its top
or bottom edge (the outer 15%, faster nearer the edge; over the header counts as the top). On pointer devices the head gets a grab cursor (`.cc-marketing__card--sortable`)
and the card being dragged is at half opacity (`.cc-marketing__card--dragging`); nothing is added to the
layout. Keyboard: the head is focusable; up and down move the card in its column, left and right move
it to the other column; on Overview or Top pages up and down move it one row. A live region says where
it went. The order is saved per viewer
(localStorage `cc-marketing-dashboard-order`).

Every card, Overview and Top pages included, has **Hide card** in its actions menu: the ellipsis menu
Website traffic already had, and a menu in the same form (tertiary sm icon button + Dropdown) added by the
script to the others, next to the period button (`.cc-marketing__head-actions`, gap `--ao-spacing-2`, no
source: first used here) or in Top pages' table toolbar. Hidden cards are saved per viewer
(`cc-marketing-dashboard-hidden`), and focus goes to the header kebab. The header kebab lists the hidden
cards under a **Hidden cards** label (`.dropdown__label`, a group of DropdownItem sm with an eye icon, then a
`.dropdown__divider`), in page order; choosing one shows that card, scrolls it into view and focuses its
head. **Reset layout** restores the default order and shows every card.

The columns end level only in the default layout. Once a card is moved or hidden the layout gets
`.cc-marketing__layout--custom` and each column keeps its own height: with Sessions by countries hidden,
the growing Referrers ring otherwise filled a 700px gap.

## Token Gaps

None in CSS. Tooltip padding and radius inside the chart canvas are copied from `LiveDashboard.js`.

## Backend (`TODO(backend:MarketingDashboard)`)

`marketing-data`, `marketing-period`, `marketing-paging`, `marketing-reports`, `marketing-widget`, `marketing-card-order`: see `HANDOVER.md`.
