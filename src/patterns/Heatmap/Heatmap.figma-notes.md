# Heatmap — Figma Notes

A value for every row and column, as shades of one hue.

## Figma Node

**None.** Code-first, for the Marketing Dashboard (2026-12-17). Flag for the designer. There is no `.figma.ts` until a node exists.

## Variants

One layout. Under 560px every other column label is hidden (wrap it in `.heatmap-card`).

## CSS Class Mapping

| Element | Class |
|---|---|
| Grid | `.heatmap` |
| Row / header row | `.heatmap__row` / `.heatmap__row--head` |
| Row label / column label | `.heatmap__day` / `.heatmap__hour` |
| Cell | `.heatmap__cell` with `--heatmap-level` 0 to 1 |
| Hidden value | `.heatmap__value` |
| Colour key | `.heatmap-key`, `.heatmap-key__ramp` |

## Token Mapping

| Property | Token |
|---|---|
| Scale | `--ao-accent-lagoon-solid` mixed 8% to 100% into `--ao-surface-primary` |
| Cell gap / radius | `--ao-spacing-0-5` / `--ao-radius-xs` |
| Labels | `--ao-font-fixed-xxs`, `--ao-text-contrast` |
| Minimum height | `--ao-size-5` |

## Token Gaps

None.

## Notes

- The scale starts from the card surface, so it runs the right way in dark mode.
- `Heatmap.js` gives it table roles and writes each value as hidden text. The pointer tip is extra.
- Needs `Tooltip.css` and `src/utils/pointer-tip.js`.
