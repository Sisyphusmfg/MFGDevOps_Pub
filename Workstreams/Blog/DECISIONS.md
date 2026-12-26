---
title: Blog — Decisions Log
doc_type: decisions-log
domain: Blog
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-26
agent_grounding: false
agent_maintenance: true
---

# Decisions Log — Blog

Why things are the way they are. Not for citing as fact.

| Date | Decision | Rationale | Status | Superseded by |
|------|----------|-----------|--------|---------------|
| 2026-11-24 | BLOG-D-01 — Create a blog for sisyphusdev.com, at `blog.sisyphusdev.com` | Marc, 2026-11-24: "I want to create a blog on the site." He chose the `blog.sisyphusdev.com` subdomain (SDEV-D-09: each app has its own subdomain). | adopted |  |
| 2026-11-24 | BLOG-D-02 — Posts are Markdown files in `Workstreams/Blog/posts/`, one per post, built into static pages at deploy | Marc chose "Markdown files in the repo" on 2026-11-24. No backend, no editor to host; the build stops on a post with bad front matter. The clause that a post is published by merging with `Status: Published` was split out on 2026-12-15 as BLOG-D-08 (PUB-D-11) and superseded by BLOG-D-11. | adopted |  |
| 2026-11-24 | BLOG-D-03 — The post list follows the layout Marc liked on X's blog: a featured latest post, then cards that each show a category flag, the title and the date | Marc, 2026-11-24: "I like the layout of https://blog.x.com/en … I like the category flag, title, and [date]." He confirmed "date". Images come later. | adopted |  |
| 2026-11-24 | BLOG-D-04 — The blog uses the same fonts and off-white background as the rest of sisyphusdev.com | Marc chose "Same as my site" on 2026-11-24. Space Grotesk headings, Inter body, `#F4F5F2` background, white cards. | adopted |  |
| 2026-11-25 | BLOG-D-05 — A post can be scheduled: a ready post with a future `date` is merged now and appears on the blog on that date (America/New_York). Until then the build leaves it out | Marc, 2026-11-25: "I want to be able to make blog posts that delay publication." Uses the existing `date` field, so no new front matter. The post's Markdown is visible in this public repository from the merge, before its date. The clause that scheduling uses `Status: Published` was split out on 2026-12-15 as BLOG-D-09 (PUB-D-11) and superseded by BLOG-D-11. Which status is ready is BLOG-D-11. | adopted |  |
| 2026-11-25 | BLOG-D-06 — Drafts are not written in this repository. The build stops on a post here whose `status` is `Draft` | Marc, 2026-11-25, asked that draft posts stay out of this repository until they are ready. He chose a failing build over a written rule only, and moving the example draft out of this repository. A draft in a public repository can be read before it is ready. The clause that a ready post uses `Status: Published` was split out on 2026-12-15 as BLOG-D-10 (PUB-D-11) and superseded by BLOG-D-11. | adopted |  |
| 2026-11-30 | BLOG-D-07 — A post with front matter `AI-Assisted: yes` shows this line at the bottom of the post body: "This post was written with AI assistance. Marc Dugas reviewed and edited it and takes editorial responsibility for it." | Marc, 2026-11-30: "Write the line at the bottom for blog posts assisted with AI." The line is a transparency notice. It is not a legal conclusion. Omit the field when the post was not written with AI assistance. Any other value stops the build. | adopted |  |
| 2026-11-24 | BLOG-D-08 — A post is published by merging a pull request with `Status: Published` (from BLOG-D-02) | Split from BLOG-D-02 on 2026-12-15 so each row holds one decision (PUB-D-11). The replaced clause was: a post is published by merging a pull request with `Status: Published`. Replaced by BLOG-D-11. | superseded | BLOG-D-11 |
| 2026-11-25 | BLOG-D-09 — Scheduling uses `Status: Published` with a future `date` (from BLOG-D-05) | Split from BLOG-D-05 on 2026-12-15 so each row holds one decision (PUB-D-11). The replaced clause was: `Status: Published` with a future `date` is the scheduled post. Replaced by BLOG-D-11. | superseded | BLOG-D-11 |
| 2026-11-25 | BLOG-D-10 — A post comes here only when it is ready, with `Status: Published` (from BLOG-D-06) | Split from BLOG-D-06 on 2026-12-15 so each row holds one decision (PUB-D-11). The replaced clause was: a ready post uses `Status: Published`. Replaced by BLOG-D-11. | superseded | BLOG-D-11 |
| 2026-12-15 | BLOG-D-11 — A post is ready when `status` is `Active` | Marc Dugas, 2026-12-15, asked to apply the metadata standard, whose `status` list has no `Published` (PUB-D-21, PUB-D-25). Merging a pull request with `status: Active` publishes the post. A future `date` on that post is the schedule (BLOG-D-05). `status: Draft` still stops the build (BLOG-D-06). The site still renders `title` as the headline. | adopted |  |
| 2026-12-15 | BLOG-D-12 — A blog post `title` stays the published headline | The migration rule (PUB-D-19) would append `Document Type` to `title`. The site renders `title`, so appending would change the live headline. Blog posts keep the clean published headline as `title`. Adopted by Marc Dugas on 2026-12-26. His words: "BLOG-D-12 is adopted." | adopted |  |
