---
name: design-audit
description: >-
  Use when reviewing a page, screen, component, or PR for visual quality, WCAG
  accessibility, spacing and type, or signs the UI looks AI-generated.
---
# Design audit

Run a structured review. Do not redesign on taste. If a DESIGN.md (or equivalent token doc) exists, treat its tokens as the visual source of truth and report drift from them. Propose visual changes only when asked to fix a finding, or when a contrast, focus, or other WCAG failure needs a repair that stays inside the existing palette and type roles.

## Method

1. Name the target (page, component, or change set) and the viewports you will check (at least a narrow ~320px width and a desktop width).
2. Read any DESIGN.md, theme tokens, and documented conventions first.
3. Inspect both source and the rendered result. Also fetch the page without JavaScript and confirm the primary content, navigation, and meaning are still present.
4. Walk the main task with the keyboard only. Note anything you could not verify as "Not verified", never as a pass.
5. Rank findings, then report. Keep P3 items few so the important ones stay visible.

**Severity**

- **P0 Blocking:** the user cannot complete a task, content is hidden or unusable, or there is a risk of data loss.
- **P1 Major:** a WCAG 2.1 AA failure, serious confusion, or a repeated systemic defect. Fix before release.
- **P2 Minor:** real friction with a workaround.
- **P3 Polish:** limited task impact. Recommendations such as "looks generic" start here unless they also break a P0/P1 rule.

A documented brand choice (a specific typeface, radius, or density) is not a finding. An unexamined default that matches common AI-generated tells is a recommendation, not a silent restyle.

## Accessibility

Baseline is WCAG 2.1 Level AA. Cite the criterion. Where WCAG 2.2 adds a tighter target, note it as additional guidance.

- **Contrast (1.4.3, 1.4.11):** normal text 4.5:1; large text (at least 24px, or 18.67px / 14pt bold) 3:1; UI component boundaries, states, and meaningful graphics 3:1 against adjacent colors. Inactive controls and logos are exempt. Measure the foreground against the actual painted background (a card, overlay, or image), including light and dark themes and the worst region of text over an image or scrim.
- **Color is not the only cue (1.4.1):** pair status color with text, an icon, or a pattern.
- **Keyboard (2.1.1, 2.1.2, 2.4.3, 2.4.7):** every pointer action has a keyboard path; no keyboard trap; logical tab order; no positive `tabindex`. Visible focus on every stop. Style `:focus-visible`, not only `:focus`. Never `outline: none` without a replacement that still meets 3:1 against adjacent colors. Prefer native `<button>`, and `<a href>` for navigation (middle-click and open-in-new-tab must work).
- **Focus not hidden (2.4.11, 2.2):** a focused control must not sit fully behind sticky chrome.
- **Names, roles, labels:** every control has an accessible name. Icon-only buttons need a descriptive name. Visible label text appears in that name. Inputs have a real `<label>`; a placeholder is not a label. Decorative images use `alt=""`; informative images describe meaning; functional images describe the action.
- **Forms:** validate on submit rather than disabling submit until the form is valid. Mark failures `aria-invalid`, point `aria-describedby` at the error, and move focus to the first invalid field. Do not block paste.
- **Hit targets (2.5.8, 2.2):** at least 24×24 CSS px, or a listed exception. Prefer 44×44 px on touch. Expanded hit areas must not overlap. Dragging needs a single-pointer alternative (2.5.7).
- **Structure:** one primary `<main>`; a sensible heading outline; a "Skip to content" link first when chrome precedes main.
- **Motion and time (2.2.2, 2.3.1):** honor `prefers-reduced-motion` (keep opacity / instant state; drop parallax, autoplay, and large movement). Content that moves, blinks, or scrolls for more than 5 seconds needs a pause control. Actionable or error toasts stay until dismissed.
- **Zoom and reflow (1.4.4, 1.4.10):** text survives 200% zoom; the page reflows at 320px width without horizontal scrolling. Do not set `maximum-scale=1` or `user-scalable=no`.
- **Live updates:** `role="status"` for polite updates; `role="alert"` only for urgent errors. Render a live region empty, then update its text.

## Type, space, and layout

- Body text starts at 1rem / 16px unless a named reason says otherwise. Rarely go below 12px. Use `rem` so user font size still applies. Form inputs should be at least 16px on mobile (iOS Safari zooms smaller fields).
- A clear role scale: heading, body, label, and metadata are distinguishable at a glance. Adjacent heading-to-body size steps should be at least 1.25×. Weights 100–300 do not belong under 18px.
- Long-form measure about 45–75 characters (aim 60–75). Unitless line-height: roughly 1.1 display, 1.2–1.3 headings, 1.5–1.6 body; at least 1.4 once text wraps to three or more lines.
- Related items sit close; distinct sections sit farther apart. The same spacing value everywhere is a smell. Inset body copy and actions from the viewport edge (include `safe-area-inset` where needed). Cards flush against a scroller edge look unfinished or clip.
- Text must remain readable if the reader resizes it or if a translated string runs long.

## Common AI-generated tells

Flag these when they look unexamined, not when DESIGN.md chose them on purpose:

- Inter, Roboto, Geist, Plus Jakarta Sans, Space Grotesk, or Fraunces used as a default face with no stated identity; oversized italic serif hero headlines.
- Purple / violet gradients, cyan-on-dark neon, gradient-filled headings, cream-beige "tasteful" page backgrounds, decorative radial halos, glowing shadows, hairline borders with wide soft shadows, grid-line backgrounds, repeating stripe gradients.
- Cards nested inside cards; a rounded-square icon tile stacked above every heading; pill chips and tiny uppercase kickers above oversized heroes; numbered "01 / 02 / 03" section labels; side-tab accent bars on rounded cards.
- Bounce or elastic easing; decorative pulsing dots or blinking carets that are not tied to real live or editable state; auto-scrolling marquees.
- Copy built from em-dash stacks, aphoristic cadence, or generic marketing buzzwords.

Also check quality defects often adjacent to those tells: gray text on a colored background, cramped padding, tight leading, skipped heading levels, tiny or all-caps body text, justified application UI, and values that sit outside the project's DESIGN.md tokens.

## Usability glance

Note high cognitive load: more than about four simultaneous choices, information the user must remember from a previous screen, equal visual weight on everything, or inconsistent patterns for the same action. Check Nielsen-style basics: visible status, plain language, way out of mistakes, consistent controls, and recognition over recall. These notes inform priority; they do not replace WCAG failures.

## Report

Lead with a short score or verdict, then P0→P3 findings. For each finding: location (file, selector, or component), evidence, user impact, WCAG criterion when it applies, and a concrete fix that stays inside the existing design system. List what you could not verify. Mention what already works so the next pass does not "fix" it.

Source: condensed in original wording from [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (Copyright 2025 Paul Bakaus, Apache License 2.0) and [jakubkrehel/skills](https://github.com/jakubkrehel/skills) (Copyright (c) 2026 Jakub Krehel, MIT License).
