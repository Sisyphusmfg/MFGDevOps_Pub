---
name: verification
description: Validates machine-first compliance after an artifact save, checking front matter, INDEX registration, and grounding flags. Run when a file is saved or updated, and when another agent calls this skill. Do not use for visual design review (design-audit) or for settling a decision (decision-review).
---

# Verification

Post-save compliance checks for machine-first artifact saves.

## When to use

Run this skill when a file is saved or updated, and when another agent calls the skill. The check is front matter and the INDEX.

- Save or update of a file in this repository
- Another agent calls this skill after it writes or updates a file
- After **`posiwid-analyst`** saves forensic analysis
- User asks to "verify the save" or "check machine-first compliance"

## Workflow

1. Identify affected domain(s) from the save report
2. Run `python3 .cursor/scripts/readme_audit.py`
3. Run `python3 scripts/check_front_matter.py`
4. Follow [`references/post-save-checklist.md`](references/post-save-checklist.md)

## Handoffs

- FAIL → saving agent
- Drift → **readme-sync**
