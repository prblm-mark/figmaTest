# MetricStrip — Figma Notes

A row of headline figures with no tiles. Use StatCard when each figure needs its own box or icon.

## Figma Node

**None.** Code-first, for the Marketing Dashboard (2026-12-17). Flag for the designer. There is no `.figma.ts` until a node exists.

## Variants

One layout, set by its own width (a container query): six across, three under 1060px, two under 560px.

## CSS Class Mapping

| Element | Class |
|---|---|
| Wrapper (the container) | `.metric-strip` |
| List | `.metric-strip__list` (a `dl`) |
| Item | `.metric-strip__item` |
| Label | `.metric-strip__label` |
| Value and change | `.metric-strip__figure`, `.metric-strip__value` + Badge `--sm` |
| Comparison | `.metric-strip__versus` |

## Token Mapping

| Property | Token |
|---|---|
| Gap | `--ao-spacing-6`; `--ao-spacing-5` at two across |
| Value | `--ao-font-fixed-xl`, bold, `--ao-leading-lg` (as StatCard Xl) |
| Label | `--ao-font-fixed-xs`, `--ao-text-contrast` |
| Comparison | `--ao-font-fixed-xxs`, `--ao-text-contrast` |

## Token Gaps

None.

## Notes

- Badge colour says whether the change is welcome; its arrow says which way it went. A rising bounce rate is up and red.
- Composes Badge.
