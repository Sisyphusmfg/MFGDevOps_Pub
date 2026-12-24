---
name: interface-values
description: >-
  Use when setting or checking typography, motion, contrast, or hit-area values
  and you need exact floors, ratios, durations, or easing rather than a full
  page audit.
---
# Interface values

Use these figures when implementing or reviewing type, color contrast, spacing, motion, and targets. If the project has a DESIGN.md or an established token, that token wins. A consistent project convention is not a finding. The same detail done two ways is a finding. Do not propose a new typeface or palette unless the task asks for an identity change.

These numbers support WCAG 2.1 AA as the conformance bar. Tighter WCAG 2.2 targets are noted where they help.

## Contrast

Measure the foreground against the background that actually paints behind it (card, overlay, or image), in every theme.

| Content | AA | AAA |
| --- | --- | --- |
| Normal text | 4.5:1 | 7:1 |
| Large text (at least 24px, or 18.67px / 14pt bold) | 3:1 | 4.5:1 |
| UI components, states, and meaningful graphics (1.4.11) | 3:1 | — |

Inactive controls and logos are exempt. Color alone must not be the only status cue (1.4.1).

When a pair fails and a fix is requested, change lightness first and keep hue, then remeasure. Mid-lightness backgrounds often cannot reach 4.5:1 even with black or white text; then the background has to move. For text over images, measure the worst region or add a scrim. Translucent and `color-mix()` colors must be measured as rendered, including the lightest and darkest content that can scroll behind them.

A custom focus ring is a 1.4.11 pair: at least 3:1 against every adjacent color it crosses. Prefer `:focus-visible`. Never remove `outline` without a verified replacement.

## Type

- **Size floors:** long-form body starts at 1rem / 16px. UI text may start at 14px, captions at 13px, and rarely below 12px. Set `font-size` in `rem`. Keep useful text selectable; `user-select: none` only on a drag or gesture surface.
- **Inputs:** at least 16px on mobile so iOS Safari does not zoom the page. Either size the field to 16px on small viewports, or keep a 16px computed size another way; do not leave 14px inputs with no mobile plan.
- **Weight:** below 18px, use 400 or heavier. Weights 100–300 belong at large display sizes (around 28px and up) and still need a contrast check.
- **Hierarchy:** few roles and families (often one or two faces; rarely more than three). Heading levels descend the scale. Adjacent heading-to-body size steps should be at least 1.25×. Name roles by use (`body`, `label`), not only by raw size.
- **Line-height (unitless):** display ~1.1; headings 1.2–1.3; body 1.5–1.6. Once text wraps to three or more lines, at least 1.4. Wider measures need more leading. Light text on a dark surface often needs a little more leading, a touch more tracking, and sometimes one step more weight.
- **Measure:** cap long-form lines at about 45–75 characters (aim 60–75).
- **Letter-spacing (in `em`):** headings at 24px and up, about −0.01em to −0.02em; uppercase labels at 14px or smaller, about 0.05em; body copy 0. Do not disable kerning.
- **Wrap:** `text-wrap: balance` on headings and short centered blocks, not on long paragraphs. `text-wrap: pretty` on body copy. `overflow-wrap: break-word` where a long URL or ID could overflow. Interface text aligns to `start`, not `justify`.
- **Numbers:** `font-variant-numeric: tabular-nums` on timers, counters, prices, and numeric columns. Prefer the CSS property over raw `font-feature-settings`.
- **Load what you use:** every weight and style the design calls for must be loaded, or the browser will fake it. Prefer `font-weight` / `font-optical-sizing: auto` over raw variation tags unless a custom axis is required.
- **Language:** set `lang` and `dir`. Do not lock zoom with `maximum-scale=1` or `user-scalable=no`.

## Targets and spacing

- WCAG 2.5.8 AA: at least 24×24 CSS px, or a listed exception (spacing, equivalent control, inline text, user-agent styling, essential size). Prefer 44×44 px on touch and about 40×40 px on dense desktop UIs. Expanded hit areas must not overlap; decorative layers get `pointer-events: none`.
- Starting gaps: about 12px between bordered or filled controls; about 24px between the visible glyphs of adjacent borderless icon or text buttons, and between unrelated groups.
- Inset actions and body text from the viewport edge (about 16px is a common floor) and add `env(safe-area-inset-*)` where devices need it. Avoid `100vw` for full-bleed bars (it can include the scrollbar).
- Related items cluster tightly; section breaks are more generous. A truncated string needs a keyboard-reachable way back to the full text (not only a hover `title`).

## Motion

Animate only when it explains a state change or the brief asks for it. Motion is never the only feedback; leave a static cue (color, icon, or label). Honor `prefers-reduced-motion`: wrap movement, scale, and blur so they are opt-in; keep short opacity fades and instant state; drop parallax and autoplay. Anything that moves, blinks, or auto-updates for more than 5 seconds needs a visible pause (2.2.2).

Use transitions (or springs that can retarget) for interactive state. Reserve one-shot keyframes for sequences that run once. High-frequency events (keystrokes, row hover, tab content swaps) change instantly or in 150ms or less on `opacity` or `background-color` only.

**Duration (desktop starting points; exits shorter than enters):**

| Element | Enter | Typical exit |
| --- | --- | --- |
| Tooltip or other small control | 150ms | shorter than enter |
| Dropdown or menu | 250ms | ~150ms |
| Modal, drawer, or panel | 350–450ms | shorter than enter |

Frequent menus may skip the open animation and only animate close. Ease-out for enters, exits, and state changes; linear for continuous loops (spinners). A CSS stand-in for a no-bounce spring is `cubic-bezier(0.2, 0, 0, 1)`. Avoid bounce or elastic curves unless the product already uses them on purpose.

**Scale and distance:** press on a button scales to 0.96 over 150ms ease-out (never on a disabled control). Small popovers enter from about 0.96–0.97; large modals from 0.98–0.99. Set `transform-origin` toward the trigger, not always the center. Travel just far enough to show direction: about 4px for a text swap, 8–32px for a dropdown or tooltip, and up to a large fraction of its own size for a sheet. If you stagger a rare first-load entrance, 100ms between semantic chunks is enough; do not stagger routine interactions. Animate only compositor-friendly properties (`transform`, `opacity`) unless a layout animation is unavoidable and measured.

Source: condensed in original wording from [jakubkrehel/skills](https://github.com/jakubkrehel/skills) (Copyright (c) 2026 Jakub Krehel, MIT License) and typography / audit notes in [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (Copyright 2025 Paul Bakaus, Apache License 2.0).
