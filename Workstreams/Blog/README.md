---
title: Blog
doc_type: readme-index
domain: Blog
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: true
agent_maintenance: true
---

# Blog

The source for the sisyphusdev blog at [blog.sisyphusdev.com](https://blog.sisyphusdev.com/). Each post is one Markdown file in `posts/`. When a change merges to `main`, the site build turns every post whose `status` is Active into a page (BLOG-D-11).

Only finished posts come here. A draft is not filed in this repository; a post is added when it is ready to publish (BLOG-D-06). A post with `status: Draft` in this folder stops the build.

When an AI tool helped write a post, set `AI-Assisted: yes` in its front matter. The build adds one line at the bottom of that post: "This post was written with AI assistance. Marc Dugas reviewed and edited it and takes editorial responsibility for it." Leave the field out when it did not. The field is described in [`Post_Template.md`](Post_Template.md) (BLOG-D-07). The line is a transparency notice. It is not a legal conclusion.

The post format is in [`Post_Template.md`](Post_Template.md). To see the blog locally, run this from the repo root:

```bash
bash scripts/build-site.sh && npx wrangler dev
```

To find a document, start at [`INDEX.md`](INDEX.md).
