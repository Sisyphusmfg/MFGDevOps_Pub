---
title: "Vendored the ASD-STE100 skill"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-12-15T19:03:00-05:00"
Pull Request: this pull request
Decisions: none
---

# 2026-12-15T19:03:00-05:00 — Cursor cloud agent

Marc Dugas asked on 2026-12-15 to add the public asd-ste100 skill (MIT, version 0.4.1) to the agent skill kit. Copied it into `.agents/skills/asd-ste100/` from https://github.com/danyuchn/asd-ste100-skill at commit c5026c9e262e62bf8c500a46a195a92b2469765f. Did not copy `.claude-plugin/`. Extended the SKILL.md description and inserted a Practical mode section (about 80% compliance) immediately before `Source and Scope`. Added pointers in `.claude/skills/asd-ste100/` and `.cursor/skills/asd-ste100/`. Registered the skill in `.agents/skills/VENDORED.md`, `Persona/INDEX.md`, root `AGENTS.md`, and the root README. `scripts/build-site.sh` does not copy `.agents/`, so this does not change sisyphusdev.com. Rollback: revert this pull request.
