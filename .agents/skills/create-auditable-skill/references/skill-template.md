# Canonical Five-Layer Skill Skeleton

```markdown
---
name: <kebab-case-slug>
description: >-
  Use when <explicit positive triggers>. Do NOT use for <explicit negative boundaries naming adjacent skills>.
---

# <Skill Title>

## Intent & Boundaries
- **Objective:** <1-2 sentences: problem solved and observable 10/10 outcome>
- **Use when:** <positive trigger signals>
- **Do NOT use when:** <negative boundaries + pointer to sibling skill if applicable>

## Hard Constraints (Deterministic)
1. <Non-negotiable rule, stated once, with observable pass/fail check>
2. <Tool order / safety / read-only / secret-handling constraint>

## Workflow
1. <Step 1>
2. <Step 2 — point to `references/<file>.md` or `scripts/<file>` instead of pasting>

## Fallbacks & Error Handling
- **If <tool/env/input missing or unreachable>:** <exact fallback behavior, never guess>
- **If <request is ambiguous>:** <default assumption or exact clarifying question>

## Output Contract (PASS / FAIL)
- **PASS output:** <observable deliverable + dated execution artifact path if applicable>
- **FAIL output:** <exact failure report format>

## Examples (2-4 Diverse Traces)
- **Example 1 (Standard):** <brief input -> key tool/reasoning steps -> output shape>
- **Example 2 (Edge / Fallback):** <brief input -> fallback triggered -> output>
- **Example 3 (Negative / Decline):** <adjacent prompt -> why this skill does not apply>

## Feedback Loop
- **Sensor:** <what observes runtime results>
- **Set point:** <target pass criteria>
- **Comparator:** <who/what compares observed vs. set point>
- **Effector:** <PR/edit mechanism — never silent self-edit>
- **Owner:** Marc Dugas
- **Cadence:** <audit cadence>
- **Execution artifact:** <repo path or TBD>
```
