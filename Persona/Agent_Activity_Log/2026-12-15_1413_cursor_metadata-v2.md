---
title: "Version 2 artifact header"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-12-15T14:13:00-05:00"
Pull Request: this pull request
Decisions: PUB-D-18, PUB-D-19, PUB-D-20, PUB-D-21, PUB-D-22, PUB-D-23, PUB-D-24, PUB-D-25, PUB-D-26, PUB-D-27, PUB-D-28, PUB-D-29, PUB-D-30, PUB-D-31, PUB-D-32, PUB-D-33, PUB-D-34, BLOG-D-08, BLOG-D-09, BLOG-D-10, BLOG-D-11, BLOG-D-12
---

# 2026-12-15T14:13:00-05:00 — Cursor cloud agent

Marc asked on 2026-12-15 to apply the version 2 artifact header in this repository and approved the machine-first guide for agent grounding. Added `Persona/Machine_First_Guide.md` (`agent_grounding: true`) and rewrote `Persona/Artifact_Metadata_Standard.md`. Recorded PUB-D-18 through PUB-D-34. Migrated artifact Markdown to snake_case keys and the seven status values. Routing READMEs that were `agent_grounding: false` are now `true` (PUB-D-23): Inbox, Persona, Reference, Blog, Goal_Agent, POSIWID_Analysis, Product_Lifecycle, and Sisyphusdev_Site. Merged activity-log entries were not rewritten. Added `scripts/check_front_matter.py` and `.github/workflows/front-matter-yaml.yml`. A live blog post is `status: Active` (BLOG-D-11); the four post pages render the same HTML. The purpose forms now emit the version 2 header. Merging deploys sisyphusdev.com (SDEV-D-05). Rollback: revert this pull request.
