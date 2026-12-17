# StatGrid — Figma Notes

Related figures in two ruled columns: change, value, label. For use inside a card.

## Figma Node

**None.** Code-first, for the Marketing Dashboard (2026-12-17). Flag for the designer. There is no `.figma.ts` until a node exists.

## Variants

One layout. Any even number of items.

## CSS Class Mapping

| Element | Class |
|---|---|
| List | `.stat-grid` (a `dl`) |
| Item | `.stat-grid__item` |
| Change | `.stat-grid__change`, `--bad` when unwelcome |
| Value / label | `.stat-grid__value` / `.stat-grid__label` |

## Token Mapping

| Property | Token |
|---|---|
| Cell padding | `--ao-spacing-4` / `--ao-spacing-5` |
| Rules | 1px `--ao-border-secondary` |
| Change | `--ao-font-fixed-xxs`, semibold, `--ao-text-success` / `--ao-text-error` |
| Value | `--ao-font-fixed-xl`, bold |
| Label | `--ao-font-fixed-xxs`, `--ao-text-contrast` |

## Token Gaps

None.

## Notes

- The change carries a sign and an arrow, so it never rests on colour alone.
