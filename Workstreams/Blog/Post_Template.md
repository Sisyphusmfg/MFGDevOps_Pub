---
title: How to write a blog post (Template)
doc_type: procedure
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---

# How to write a blog post

A draft is not filed in this repository (BLOG-D-06). This page is the post format. A post comes here only when it is ready: `status: Active` (BLOG-D-11). A post here with `status: Draft` stops the build.

1. Copy the block below into a new file in `posts/`, named `YYYY-MM-DD_Blog_Short_Title.md`. The page address comes from the name: `2026-11-24_Blog_Short_Title.md` becomes `blog.sisyphusdev.com/blog/short-title/`. Set `slug:` to choose a different one.
2. Fill in the front matter and write the post below it. If an AI tool helped write the post, set `AI-Assisted: yes`. Omit that field when it did not.
3. Add a row for the file to the post register in [`INDEX.md`](INDEX.md).
4. Set `status: Active` and open a pull request. Merging publishes the post (BLOG-D-11). Publishing is a publication (PUB-D-04): the pull request says so.
5. To schedule a post (BLOG-D-05), set `status: Active` and set `date` to the day it should appear. Merge any time before then. The site checks once a week, on Monday at 11:15 UTC (about 6:15 AM New York time in winter, 7:15 AM in summer), and rebuilds when a scheduled date has arrived. A dated post can go live up to six days after its date. The post's Markdown is public in the repository from the merge.

```markdown
---
title: "The post title"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: YYYY-MM-DD
agent_grounding: false
category: Systems
date: YYYY-MM-DD
summary: "One sentence for search engines and link previews."
AI-Assisted: yes
---

The first paragraph.

## A section heading

More text, with **bold**, *italic*, `code` and [a link](https://example.com).

- A list item
- Another

> A quote.
```

| Field | Required | Notes |
|-------|----------|-------|
| `title` | Yes | Quote it if it contains `: ` |
| `category` | Yes | Shown as the flag on the card. Keep a short list (e.g. Systems, Manufacturing, AI, Tools) |
| `date` | Yes | `YYYY-MM-DD`, New York time. Newest post is featured at the top. A Published post with a later date is scheduled and appears on that date |
| `Status` | Yes | `Published` in this repository. A `Draft` is not filed here; a Draft in this folder stops the build |
| `summary` | No | Used in the page description |
| `slug` | No | Lowercase words joined by hyphens |
| `AI-Assisted` | No | Set `yes` when an AI tool helped write the post. The build then adds this line at the bottom of the post body, in the page HTML, before the footer: "This post was written with AI assistance. Marc Dugas reviewed and edited it and takes editorial responsibility for it." Omit the field when the post was not written with AI assistance. Any other value stops the build (BLOG-D-07). The line is a transparency notice. It is not a legal conclusion |

The build supports headings (`##`–`####`), paragraphs, bulleted and numbered lists, quotes, code blocks, inline code, links, bold and italic. HTML in a post is shown as text, not run. Images come later (BLOG-D-03).

Preview posts, drafts and scheduled ones included, from any folder of post files: `node scripts/build-blog.mjs <posts folder> /tmp/blog --drafts`, then open `/tmp/blog/index.html`. Add `--today=YYYY-MM-DD` to see the blog as it will be on a given day.
