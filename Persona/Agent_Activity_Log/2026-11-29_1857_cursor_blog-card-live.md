---
Document Type: Agent Activity Entry
doc_type: record
Status: Active
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-11-29T18:57:00-05:00"
Pull Request: this pull request
Decisions: SDEV-D-05
---

# 2026-11-29T18:57:00-05:00 — Cursor cloud agent

Marc asked to mark the homepage Blog card Live. In `Workstreams/Sisyphusdev_Site/site/public/apps.json`, set the Blog `status` to Live and shortened `desc` to "Notes on manufacturing, systems and AI." Left `name`, `host`, `tags`, `href` and `cta` unchanged. Updated the `apps.json` row in `Workstreams/Sisyphusdev_Site/INDEX.md` so the register matches: 3 Live, 2 Planned. The home page counts are computed from `apps.json`, so `index.html` is unchanged. Merging deploys sisyphusdev.com (SDEV-D-05). Rollback: revert this pull request. The next deploy restores the Building card and the longer description.
