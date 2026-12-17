# GeoMap — Figma Notes

A world map shaded by value, with zoom.

## Figma Node

**None.** Code-first, for the Marketing Dashboard (2026-12-17). Flag for the designer. There is no `.figma.ts` until a node exists.

## Variants

Default, zoomed (`.geo-map--zoomed`) and dragging (`.geo-map--dragging`). Zoom steps: 1, 1.5, 2.5 and 4 times.

## CSS Class Mapping

| Element | Class |
|---|---|
| Wrapper | `.geo-map` |
| Map | `.geo-map__svg` |
| Country / with data | `.geo-map__country` / `--data` with `--geo-map-level` 0 to 1 |
| Zoom buttons | `.geo-map__zoom`, Button secondary sm icon, `data-zoom="in"` / `"out"` |

## Token Mapping

| Property | Token |
|---|---|
| No data | `--ao-surface-secondary` |
| Scale | `--ao-accent-lagoon-solid` mixed 30% to 100% into `--ao-surface-secondary` |
| Borders | 1px `--ao-surface-primary`; `--ao-text-primary` on hover |
| Button gap | `--ao-spacing-3` |

## Token Gaps

None.

## Notes

- The scale starts from the no-data colour. Mixed into the card surface instead, countries with data came out darker than those without in dark mode.
- When zoomed: drag, click to centre, or focus the map and use the arrow keys.
- The map is one image to a screen reader, so always put the main values in a table beside it.
- Outlines: jsVectorMap 1.6.0, MIT licence, notice kept in `world-map-data.js`. No map library is loaded.
- Needs `Tooltip.css` and `src/utils/pointer-tip.js`. Composes Button.
