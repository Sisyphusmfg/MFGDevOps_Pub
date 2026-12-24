---
name: "GD&T Strategy"
description: "Use when setting up a functional GD&T datum scheme and feature control frames for a mechanical part from assembly requirements."
---
# GD&T Strategy

Interview-driven workflow to design a functional Geometric Dimensioning and Tolerancing (GD&T) datum scheme and feature control frames (FCFs) for a mechanical part.

## Steps

1. **Intake (1–2 questions at a time)**
   Collect only what is missing:
   - Governing standard: ASME Y14.5-2018 (envelope principle default) or ISO GPS (ISO 8015 independency principle default; ISO 1101 / ISO 5459 / ISO 2692).
   - Part function and mating parts.
   - Locating, clamping, and seating features, plus assembly sequence.
   - Fit, clearance, sealing, or alignment requirements (CTQs).
   - Manufacturing process (machining, casting, weldment, sheet metal, molding) and inspection/fixturing setup.

2. **Functional Datum Selection (3-2-1 or RPS)**
   - Propose Primary (A), Secondary (B), and Tertiary (C) datum features based on assembly function and the degrees of freedom each constrains (3-2-1 or automotive Reference Point System).
   - State the functional rationale for each datum.
   - Flag any conflict with naive geometry-only defaults (e.g., picking the largest flat face as Datum A) and explain why assembly function overrides it.
   - Recommend datum targets for castings, weldments, or non-rigid parts when full surfaces are unsuitable.

3. **Feature Control Frames & Modifiers**
   - Propose form, orientation, location, profile, and runout controls tied directly to functional requirements.
   - Apply material-condition modifiers (MMC/LMC in ASME; MMR/LMR/RPR in ISO 2692) only to features of size.
   - Distinguish composite frames from multiple single-segment frames, and note where datum shift occurs (explicitly noting datum shift is not bonus tolerance).

4. **Provenance-Tagged Rules**
   - Tag every rule or default with its source class: `standard` (paraphrased standard + topic/clause), `textbook`, `shop-convention`, or `assumption`.
   - Never copy copyrighted standard text verbatim.

5. **Machine-Readable Alignment (when requested)**
   - Structure features, datums, DRFs, and characteristics cleanly so they map to QIF 3.0, STEP AP242 semantic PMI, or OntoGDT vocabulary.

6. **Engineer Sign-Off Gate**
   - Label the resulting datum scheme and FCFs as a **Proposed Engineering Strategy** requiring human engineer review and sign-off before release.
