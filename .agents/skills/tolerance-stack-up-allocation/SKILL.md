---
name: "Tolerance Stack-Up & Allocation"
description: "Use when running 1D worst-case, RSS, or Monte Carlo tolerance stack-ups, ranking contributors, or recommending tolerance reallocations for mechanical assemblies."
---
# Tolerance Stack-Up & Allocation

Structured workflow for 1D worst-case, RSS, and Monte Carlo tolerance stack-ups, contributor ranking, and tolerance reallocation on mechanical assemblies.

## Steps

1. **Define the Functional Requirement**
   - State the target gap, clearance, interference, or alignment requirement (nominal and allowable min/max), the measurement axis/direction, and the governing standard (ASME Y14.5 vs. ISO GPS).

2. **Build the Dimension Loop**
   - List every contributor in sign-consistent order: part size dimensions, geometric tolerances (position, profile, runout, orientation, and form where it enters the stack), and assembly float/shift (fastener clearance, datum shift — kept separate from bonus tolerance).
   - Tag every input with its evidence basis: `drawing`, `CAD`, `process-data`, or `assumption`.
   - Never invent process capability (Cp/Cpk) or defect history; if missing, mark it explicitly as an assumption.

3. **Compute the Stack (run exact math in Python)**
   - **Worst-Case (WC):** linear sum of tolerances along the loop.
   - **Root Sum of Squares (RSS):** statistical stack assuming independent normal distributions; state the assumed sigma level (default 3-sigma) and note sensitivity to mean shifts.
   - **Monte Carlo:** run a reproducible Python simulation (fixed seed, e.g., 100,000 samples) when non-normal distributions, radial/2D effects, or datum/assembly shift matter.

4. **Rank Contributors**
   - Output a clean table ranking every contributor by % of worst-case range and % of statistical variance.

5. **Recommend Reallocations**
   - Propose concrete tolerance reallocations — tighten high-impact/low-cost contributors and loosen low-impact/high-cost ones — keeping geometric tolerances allocated directly where appropriate rather than forcing everything into plus/minus.

6. **Engineer Sign-Off Gate**
   - Present the stack-up and reallocation plan as a **Proposed Engineering Analysis**, listing every `assumption` that must be verified against drawings or process data before release.
