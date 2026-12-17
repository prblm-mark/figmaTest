# SplitBar — Figma Notes

One whole split into parts, each label sitting over its own segment, so it needs no legend.

## Figma Node

**None.** Code-first, for the Marketing Dashboard (2026-12-17). Flag for the designer. There is no `.figma.ts` until a node exists.

## Variants

Any number of parts; three or four read best. Under 480px of its own width the type steps down and the icons go.

## CSS Class Mapping

| Element | Class |
|---|---|
| Wrapper (the container) | `.split-bar` |
| List / part | `.split-bar__parts` / `.split-bar__part` |
| Label, value, note | `.split-bar__label`, `__value`, `__note` |
| Segment | `.split-bar__segment` |

## Token Mapping

| Property | Token |
|---|---|
| Segment height | `--ao-spacing-5` |
| Gap between segments | `--ao-spacing-0-5` |
| End radius | `--ao-radius-sm` |
| Segment colour | `--split-bar-colour`, an `--ao-accent-*-solid` |
| Value | `--ao-font-fixed-xl`, bold |

## Token Gaps

None.

## Notes

- Set `--split-bar-share` (a number) and `--split-bar-colour` on each part.
- A part under about 15% will not hold its label on a phone.
