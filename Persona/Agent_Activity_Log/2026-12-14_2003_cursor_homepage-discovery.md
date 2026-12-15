---
Document Type: Agent Activity Entry
doc_type: record
Status: Active
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-12-14T20:03:00-05:00"
Pull Request: this pull request
Decisions: MPUB-D-04, MPUB-D-05, MPUB-D-30
---

# 2026-12-14T20:03:00-05:00 — Cursor cloud agent

Marc adopted MPUB-D-04, MPUB-D-05 and MPUB-D-30 option 1 on 2026-12-14. The build now writes the homepage app cards from `apps.json` into `dist/index.html`, so the five cards and the count are in the HTML. The status filters hide and show those cards. `.card[hidden] { display: none; }` keeps a filtered-out card hidden, because the card's flex layout was overriding the hidden state. The accessibility statement's known limit for the home list now matches that. `scripts/build-llms.mjs` writes `/llms.txt` from `apps.json` and the built pages: every app, plus privacy, accessibility, the blog and the three purpose tools. `scripts/build-discovery.mjs` writes one sitemap per host (`sisyphusdev.com`, `www`, `purpose.sisyphusdev.com`, `blog.sisyphusdev.com`), a markdown alternate of the home page, each tool and each blog page, one canonical link, and JSON-LD. The Worker serves `/sitemap.xml` for the request host and sets `text/plain` on `/llms.txt` and `text/markdown` on the markdown files. `robots.txt` still starts with `User-agent: *` and `Allow: /` (MPUB-D-25) and now names the four sitemaps. The 404 page is a template for missing URLs, so it has no canonical link and is not in a sitemap. Merging deploys sisyphusdev.com (SDEV-D-05). Rollback: revert this pull request, or revert one of the item commits. The next deploy restores the previous pages.
