---
title: Blog — Domain Index
doc_type: readme-index
domain: blog
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-26
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---

# Blog — Domain Index

The sisyphusdev blog at `blog.sisyphusdev.com`: one Markdown file per post in `posts/`, built into static pages when the site deploys.

## Document Control

| Field | Value |
|-------|-------|
| Domain | blog |
| Owner | Marc Dugas |
| Last Updated | 2026-12-26 |
| Parent | Root [`README.md`](../../README.md) |

## Question → authoritative document

| If the question is about… | Authoritative document | Rank |
|---|---|---|
| How to write, publish and schedule a post, when to set `AI-Assisted`, and why a draft is not filed here | [`Post_Template.md`](Post_Template.md) | 1 |
| How an agent drafts a post with the owner, without filing a Draft here | [`../../.agents/skills/blog-post-creation/SKILL.md`](../../.agents/skills/blog-post-creation/SKILL.md) | 1 |
| What a post page and the post list look like, and how posts are built | [`../../scripts/build-blog.mjs`](../../scripts/build-blog.mjs) | 1 |
| The markdown alternate, canonical link and BlogPosting data on a post | [`../../scripts/build-discovery.mjs`](../../scripts/build-discovery.mjs) | 1 |
| Which posts exist | Post register, below | 1 |
| Whether the blog is live | [`../Sisyphusdev_Site/Sisyphusdev_Site_Status.md`](../Sisyphusdev_Site/Sisyphusdev_Site_Status.md) | 1 |
| Why the blog is built this way | [`DECISIONS.md`](DECISIONS.md) | — |

## Document register (on-disk)

| File | Updated | Rank | Description |
|------|---------|------|-------------|
| [`INDEX.md`](INDEX.md) | 2026-12-26 | 1 | This file — domain router |
| [`README.md`](README.md) | 2026-12-15 | — | Human onboarding. Points at the `AI-Assisted` field |
| [`AGENTS.md`](AGENTS.md) | 2026-12-15 | — | Agent instructions for this domain |
| [`DECISIONS.md`](DECISIONS.md) | 2026-12-26 | — | Decision log: BLOG-D-01 to BLOG-D-12. A ready post uses `status: Active` (BLOG-D-11). A blog post `title` stays the published headline (BLOG-D-12) |
| [`Post_Template.md`](Post_Template.md) | 2026-12-15 | 1 | Post front matter, including optional `AI-Assisted: yes` (BLOG-D-07), file naming, the Markdown the build supports, how to publish and how to schedule a post (BLOG-D-05, weekly Monday check, SDEV-D-13); a draft is not filed here (BLOG-D-06) |

## Post register

Posts with `status: Active` appear on the blog from their date (BLOG-D-11). A draft is not filed in this repository (BLOG-D-06). One row per file in `posts/`.

| File | Date | Category | Status | Title |
|------|------|----------|--------|-------|
| [`posts/2026-11-25_Blog_From_README_To_Rulebook.md`](posts/2026-11-25_Blog_From_README_To_Rulebook.md) | 2026-11-25 | Systems | Active | From README to rulebook: Turning Engineering Knowledge Into Guidance People and Agents Can Follow |
| [`posts/2026-11-29_Blog_Thank_You_For_Writing_It_Down.md`](posts/2026-11-29_Blog_Thank_You_For_Writing_It_Down.md) | 2026-11-29 | Systems | Active | Thank you for writing it down: what a harness engineering article changed in my repositories |
| [`posts/2026-11-29_Blog_IOED_Is_the_FMEA_of_Knowledge.md`](posts/2026-11-29_Blog_IOED_Is_the_FMEA_of_Knowledge.md) | 2026-11-29 | Systems | Active | The illusion of explanatory depth is the FMEA of knowledge |
| [`posts/2026-11-29_Blog_Why_AI_Factory_Needs_Digital_Twin.md`](posts/2026-11-29_Blog_Why_AI_Factory_Needs_Digital_Twin.md) | 2026-11-29 | Systems | Active | Why an AI-Enabled Factory Needs a Digital Twin (Not Just Better Dashboards) |
| [`posts/2026-12-25_Blog_Hypothesis_Future_AI_Use.md`](posts/2026-12-25_Blog_Hypothesis_Future_AI_Use.md) | 2026-12-25 | AI | Active | A Hypothesis for the Future of AI Use |

## Agent layer register (outside this folder, owned here)

| File | Date | authority_rank | Description |
|------|------|----------------|-------------|
| [`../../scripts/build-blog.mjs`](../../scripts/build-blog.mjs) | 2026-12-23 | 1 | Builds `dist/blog/` from `posts/`: post list with a featured latest post, category flags and filter, one page per post. A post with `AI-Assisted: yes` gets a plain-HTML line at the bottom of the post body (BLOG-D-07). Leaves out Active posts dated after today (New York) and writes `schedule.json` with the next scheduled date (BLOG-D-05, BLOG-D-11). Stops on a `status: Draft` post (BLOG-D-06) and on an `AI-Assisted` value other than `yes`. Footer on the index and each post links to `/privacy`, `/accessibility` and `/feedback`. No dependencies. `scripts/build-discovery.mjs` then adds the canonical link, Blog or BlogPosting JSON-LD, and `index.md` (MPUB-D-30) |
| [`../../scripts/test/build-blog.test.mjs`](../../scripts/test/build-blog.test.mjs) | 2026-12-23 | — | Tests, including the AI-assistance line and the footer Privacy, Accessibility and Feedback links. Run `node --test scripts/test/build-blog.test.mjs` |
| [`../../.agents/skills/blog-post-creation/SKILL.md`](../../.agents/skills/blog-post-creation/SKILL.md) | 2026-12-24 | 1 | Conversational blog-post drafting. A Draft post is not filed in this repository (BLOG-D-06) |

## Cross-links

| Domain | INDEX |
|--------|-------|
| Sisyphusdev_Site | [`../Sisyphusdev_Site/INDEX.md`](../Sisyphusdev_Site/INDEX.md) |
