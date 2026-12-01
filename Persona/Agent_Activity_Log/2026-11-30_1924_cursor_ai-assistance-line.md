---
Document Type: Agent Activity Entry
doc_type: record
Status: Active
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-11-30T19:24:00-05:00"
Pull Request: this pull request
Decisions: BLOG-D-07, PUB-D-04, PUB-D-13, SDEV-D-05
---

# 2026-11-30T19:24:00-05:00 — Cursor cloud agent

Marc asked for a line at the bottom of blog posts written with AI assistance. Added optional front matter `AI-Assisted: yes`. When the value is `yes`, the blog build writes this sentence at the end of the post body, in the page HTML, before the footer: "This post was written with AI assistance. Marc Dugas reviewed and edited it and takes editorial responsibility for it." The line is a transparency notice. It is not a legal conclusion. Marked the four published posts. Documented the field in `Workstreams/Blog/Post_Template.md` and `Workstreams/Blog/README.md`, and recorded BLOG-D-07. The generator writes HTML pages only, so there is no separate Markdown or feed copy of the line. Merging deploys sisyphusdev.com and blog.sisyphusdev.com (SDEV-D-05). Rollback: revert this pull request. The next deploy removes the line.
