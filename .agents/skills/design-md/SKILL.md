---
name: design-md
description: >-
  Use when writing, updating, or implementing UI against a DESIGN.md file that
  records brand colors, typography, spacing, and other visual tokens for coding
  agents.
---
# DESIGN.md

A DESIGN.md file is the hand-off artifact for visual identity. The owner (or an adopted design) decides how the product looks. Agents read this file and build to it; they do not invent a new look, swap typefaces, or "improve" the palette on their own.

Tokens are the normative values. Prose explains why those values exist and how to apply them. If token and prose disagree, follow the tokens and flag the mismatch.

## File shape

Two layers, in one plain-text file at the project root (or the path the project already uses):

1. **YAML tokens** — either as front matter between `---` lines, or as fenced `yaml` blocks inside the matching `##` sections, or both. All YAML blocks merge into one token tree. Each top-level key may appear only once.
2. **Markdown body** — short rationale under `##` headings.

Keep tokens tight: every entry should be a value the project actually uses. Prefer the project's existing token names over renaming them to a generic scale. Omit a section rather than inventing unused rules.

### Token schema

```yaml
version: "alpha"          # optional
name: <product or system name>
description: <one-line identity>   # optional
omitted: [<section names intentionally left out>]  # optional
colors:
  primary: "#1A1C1E"
  # nested groups are allowed, e.g. colors.light.surface
typography:
  body:
    fontFamily: Source Sans 3
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0em
rounded:
  sm: 4px
  md: 8px
spacing:
  sm: 8px
  md: 16px
motion:
  fast:
    duration: 150ms
    timingFunction: ease-out
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    padding: 12px 24px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
```

**Types**

- **Color:** any CSS color (`#RRGGBB`, `rgb()`, `oklch()`, named, `color-mix()`, and so on). Hex is a portable default; keep an incumbent format when it is already the source of truth.
- **Dimension:** number plus `px`, `em`, or `rem`.
- **Duration:** number plus `ms`.
- **Typography object:** `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`, and optionally `fontFeature`, `fontVariation`.
- **Motion object:** `duration`, `delay`, `timingFunction`.
- **Reference:** `{path.to.token}`, for example `{colors.primary}`. Components may reference primitives. Do not introduce broken refs.

**Component properties** supported by the format: `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`. Variants are sibling keys by naming (`button-primary`, `button-primary-hover`, `button-primary-focus`). Shadows, focus rings, borders, and motion that do not fit those properties belong in the prose (or a project sidecar), not as invented schema keys.

## Section order

Present sections that exist must appear in this order. Aliases in parentheses are accepted:

1. Overview (Brand & Style)
2. Colors
3. Typography
4. Layout (Layout & Spacing)
5. Elevation & Depth (Elevation)
6. Shapes
7. Motion & Micro-interaction (Motion, Motion & Micro-interactions)
8. Voice & Content Strategy
9. Components
10. Do's and Don'ts

Unknown headings should be preserved, not rejected. New visual guidance should still use the list above when it fits. Link out to component source with a project-relative pointer if the kit is too large for the file, but keep the tokens for those components in this file.

## Writing or refreshing a file

Do not silently overwrite an existing DESIGN.md. Show it, then refresh, merge, or replace only with an explicit choice.

Extract from what already ships, in this order:

1. CSS custom properties and global stylesheets
2. Theme or design-token files (including Tailwind theme config and Style Dictionary / DTCG `tokens.json`)
3. Shared button, input, card, and navigation components
4. Computed styles from a rendered page when tools allow it, to catch values tokens missed

Group colors by role (text, surface, accent, danger), not by raw swatch count. Record typography as roles (display, heading, body, label, caption), each with family, size, weight, and line-height. Record the spacing and radius scales the code already uses. In prose, say how to apply them: which accent is for primary actions, what must never happen (for example "do not nest cards" or "do not introduce a second body face"), and which contrasts were checked.

Before calling the file done:

- Every `{token}` reference resolves.
- Primary text-on-background and button label-on-fill pairs meet WCAG 2.1 AA (4.5:1 normal text, 3:1 large text and UI chrome). If a pair fails, fix the token values with the owner, do not leave a known fail as official.
- No unused placeholder tokens, and no palette or typeface that does not appear in the product.

Optional lint or export tools may exist for this format; they are not required. The same checks can be done by reading the file and measuring the pairs.

## Following the file when building or reviewing

- Reuse the named tokens and component recipes. Do not introduce a new color, font, radius, or spacing step unless the owner updates DESIGN.md first.
- If implementation drifts from the tokens, report it as a defect (wrong value, hard-coded one-off, or missing state such as hover or focus).
- If the request is a new visual identity, stop and get the DESIGN.md updated first, then implement. Polish and bugfixes stay inside the current system.
- When a needed value is missing (for example a focus ring or disabled state), ask, or add a clearly marked proposal in prose; do not silently extend the identity.

Source: condensed in original wording from [google-labs-code/design.md](https://github.com/google-labs-code/design.md) (Apache License 2.0; DESIGN.md format specification) and the DESIGN.md authoring guidance in [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (Copyright 2025 Paul Bakaus, Apache License 2.0).
