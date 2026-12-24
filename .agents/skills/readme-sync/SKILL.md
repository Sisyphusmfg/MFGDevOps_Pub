---
name: readme-sync
description: Synchronizes README and INDEX registers with on-disk artifacts, then reports remaining drift. Use when bulk saves occur or the user mentions README drift, INDEX drift, or stale document registers. Do not use to scaffold a new domain (machine-first-scaffold) or to check one save (verification).
---

# Readme Sync

Coordinate README and INDEX alignment after artifact saves or domain changes.

## When to use

- 2+ artifacts saved or moved
- New domain promoted via machine-first-scaffold
- User asks to "sync READMEs"

## Workflow

1. **Identify scope** — the domains that changed, unless the owner asks for a full-tree report
2. **Run audit**
   ```bash
   python3 .cursor/scripts/readme_audit.py
   ```
   Optional scoped path: `python3 .cursor/scripts/readme_audit.py Persona`
3. **Fix INDEX registers** — add orphans; mark true ghosts `⚠️ Missing on disk`. When a register row's words change, set that INDEX `last_updated` (`YYYY-MM-DD`). A date-only edit does not close a stale README.
4. **Fix root alignment** — README subfolder index + AGENTS domain list
5. **Report remaining drift** — do not silently merge conflicts

## Rules

- INDEX is canonical for routing; README is human onboarding
- Never merge DECISIONS content into INDEX register prose
- State conflicts explicitly — do not silently merge
