---
title: "Visitor feedback form and privacy notice update"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-23
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-12-23T08:19:00-05:00"
Pull Request: this pull request
Decisions: PUB-D-03, PUB-D-04, PUB-D-08, PUB-D-13, SDEV-D-05
---

# 2026-12-23T08:19:00-05:00 — Cursor cloud agent

Marc asked for a hosted `/feedback` form, a `POST /feedback` Worker handler, and a `/privacy` update. Added `Workstreams/Sisyphusdev_Site/site/public/feedback.html`, served at `/feedback` on every host. The Worker injects `TURNSTILE_SITE_KEY` at request time, or shows a configuration notice and still returns 200. `POST /feedback` limits payload size, rate-limits by `CF-Connecting-IP`, checks Turnstile, and sends mail through the `FEEDBACK_EMAIL` binding. The maintenance inbox is read from `FEEDBACK_BOT_EMAIL` and is not written in the tree. Updated `/privacy` for the form, CCPA/CPRA, and the 2027 state laws, and added `/privacy.md`. Footer links on the site pages now include Feedback. Merging deploys sisyphusdev.com (SDEV-D-05). Rollback: revert this pull request.
