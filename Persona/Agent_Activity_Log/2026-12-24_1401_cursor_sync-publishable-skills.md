---
title: "Sync publishable skills and public kit tooling"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-24
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-12-24T14:01:00-05:00"
Pull Request: this pull request
Decisions: PUB-D-03, PUB-D-04, PUB-D-08, PUB-D-13, PUB-D-35, PUB-D-36, PUB-D-37
---

# 2026-12-24T14:01:00-05:00 — Cursor cloud agent

Marc asked to sync publishable skills and non-G-* setup into this public repository. Canonical skills stay in `.agents/skills/` with pointers in `.cursor/skills/` and `.claude/skills/` (PUB-D-35). Added sanitized skills for research, verification, blog drafting, GD&T, design review, skill authoring, and related public procedures. Merged public-safe improvements into the existing goal, POSIWID, scaffold, and decision-review skills without replacing their public adaptations. Added a sanitized `scripts/skill_eval/` harness, INDEX audit, markdown chunker, decision-ID collision check, and public-safe Cursor hooks and rules. Database-index skills and `.cursor/local/` overlays were not added (PUB-D-36, PUB-D-37). Rollback: revert this pull request.
