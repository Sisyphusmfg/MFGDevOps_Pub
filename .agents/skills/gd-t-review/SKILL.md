---
name: "GD&T Review"
description: "Use when checking a mechanical drawing, MBD PMI set, or proposed GD&T scheme for ASME Y14.5-2018 or ISO GPS syntax, datum validity, modifier rules, and control hierarchy."
---
# GD&T Review

Structured checklist for reviewing a mechanical drawing, MBD PMI set, or proposed GD&T scheme against ASME Y14.5-2018 or ISO GPS.

## Steps

1. **Confirm Governing Standard**
   - Identify ASME Y14.5-2018 (Rule #1 envelope principle default) vs. ISO GPS (ISO 8015 independency principle default).
   - Flag any silent mixing of ASME and ISO symbols, modifiers, or defaults.

2. **Syntax & Obsolete Symbols**
   - Verify feature control frame structure: geometric symbol | tolerance zone shape, value, and modifiers | datum references in precedence order with modifiers.
   - Under ASME Y14.5-2018, flag obsolete symbols (concentricity, symmetry) and recommend position or runout alternatives.

3. **Datum & DRF Validity**
   - Check that the datum reference frame constrains the required degrees of freedom without unintended over- or under-constraint.
   - Verify secondary and tertiary datum features are themselves oriented/located relative to higher-precedence datums.
   - Check datum target definitions, multiple-feature datums, and radial pattern datums for completeness.

4. **Modifier Rules**
   - Verify MMC/LMC (ASME) or MMR/LMR/RPR (ISO 2692) are applied only to features of size — never to planar surfaces, runout, or form-only controls on non-FOS.
   - Verify datum shift is not treated as bonus tolerance.

5. **Control Hierarchy & Frame Semantics**
   - Check refinement consistency (orientation tighter than location; form tighter than size/orientation where applicable), verifying each case against the governing standard rather than applying a blanket rule.
   - Verify composite vs. multiple single-segment frame usage matches the functional intent (orientation-only vs. orientation+location refinement).

6. **Report Findings**
   - Group findings into **Error** (standard violation), **Warning** (ambiguity or functional risk), and **Note** (convention or assumption).
   - Tag every rule cited with its provenance (`standard`, `textbook`, `shop-convention`, or `assumption`), paraphrasing standards without copying copyrighted text.
   - State clearly that automated review does not certify assembly function or replace engineer sign-off.
