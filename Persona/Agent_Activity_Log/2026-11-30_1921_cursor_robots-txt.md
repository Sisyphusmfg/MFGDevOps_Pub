---
Document Type: Agent Activity Entry
doc_type: record
Status: Active
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-11-30T19:21:00-05:00"
Pull Request: this pull request
Decisions: MPUB-D-25, SDEV-D-05
---

# 2026-11-30T19:21:00-05:00 — Cursor cloud agent

Marc asked to add a robots.txt that allows every crawler, including AI crawlers, and to open the pull request. Added `Workstreams/Sisyphusdev_Site/site/public/robots.txt` with `User-agent: *` and `Allow: /`, and no Sitemap line. `scripts/build-site.sh` already copies `site/public/` to `dist/`, so the file is served at `/robots.txt`. The Worker does not redirect that path on sisyphusdev.com, www, purpose, blog, or preview hosts. Registered the file in the site INDEX and recorded the blocked live fetch in the status file. Merging deploys sisyphusdev.com (SDEV-D-05). Rollback: revert this pull request. The next deploy removes the file.
