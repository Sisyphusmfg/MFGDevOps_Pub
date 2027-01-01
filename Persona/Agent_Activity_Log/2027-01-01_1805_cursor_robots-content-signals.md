---
title: "Publish Content Signals in robots.txt"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2027-01-01
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2027-01-01T18:05:15-0500"
Pull Request: https://github.com/Sisyphusmfg/MFGDevOps_Pub/pull/49
Decisions: PUB-D-03, PUB-D-04, PUB-D-08, PUB-D-13, SDEV-D-05
---

# 2027-01-01T18:05:15-0500 — Cursor cloud agent

The site owner decided on Jan 1, 2027 to publish an AI-usage preference in `robots.txt` using Cloudflare's Content Signals Policy, allowing search, AI input, and AI training. Updated `Workstreams/Sisyphusdev_Site/site/public/robots.txt`: kept `User-agent: *`, `Allow: /`, and the four Sitemap lines; added `Content-Signal: search=yes, ai-input=yes, ai-train=yes`; and included Cloudflare's CC0 Content Signals Policy comment block. The same file is served at `/robots.txt` on sisyphusdev.com, www, purpose, and blog. Updated `scripts/build-discovery.mjs` so the build still requires the allow policy and now requires the Content-Signal line, and updated `scripts/test/build-discovery.test.mjs`. Updated the site INDEX register, `Site_Deploy_Procedure.md`, and `Sisyphusdev_Site_Status.md`. Read-only Cloudflare API: `is_robots_txt_managed` is false and `bot_preference_sync_enabled` is false; live `/robots.txt` currently matches the origin file with no managed prepend. Merging deploys sisyphusdev.com (SDEV-D-05). Rollback: revert this pull request. The next deploy restores the previous `robots.txt`. Crawlers may cache `robots.txt` for up to about 24 hours.
