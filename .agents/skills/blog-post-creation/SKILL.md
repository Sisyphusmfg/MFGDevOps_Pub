---
name: blog-post-creation
description: >-
  Use when the owner asks to write, develop, or work a blog post, or brings a
  thesis for blog.sisyphusdev.com. Conversational back and forth: thesis,
  mechanism probe, claim ledger, research, outline, then a draft in his
  voice. Tell him what is not supported and go find more information
  before any prose. Do not start a draft he did not ask for. Do not file a
  Draft post in this repository.
---

# Blog post creation

Conversational skill for a post on `blog.sisyphusdev.com`. The owner is the HITL judge on every decision, including what the post claims. This skill never marks a claim true and never sets `status: Active` itself.

**Route:** root [`README.md`](../../../README.md) → [`Workstreams/Blog/INDEX.md`](../../../Workstreams/Blog/INDEX.md) → [`Workstreams/Blog/AGENTS.md`](../../../Workstreams/Blog/AGENTS.md).

**Post format:** Blog INDEX → [`Workstreams/Blog/Post_Template.md`](../../../Workstreams/Blog/Post_Template.md). Open that file before copying its front matter. Categories it names: Systems, Manufacturing, AI, Tools.

**Public rules:** BLOG-D-06: a draft is not filed in this repository. BLOG-D-07: `AI-Assisted: yes` prints the transparency line. BLOG-D-11: a ready post uses `status: Active`.

## Hosts

| Host | What it reads |
|------|----------------|
| Cursor | This file |
| Claude | [`.claude/skills/blog-post-creation/SKILL.md`](../../../.claude/skills/blog-post-creation/SKILL.md), which points here |
| Gemini | Canonical copy is this file in `.agents/skills/` |
| Grok Bot | This file, when the bot is told to follow it |

## When to use

The owner asks to write, develop, or work a blog post, or he brings a thesis for the blog. That ask is the trigger. One post per conversation unless he opens a second.

## When not to use

- He has not asked for a post. Do not open a draft because a session produced a good paragraph.
- He asks only to publish a post that already exists. Follow [`Workstreams/Blog/AGENTS.md`](../../../Workstreams/Blog/AGENTS.md).
- He asks for a POSIWID account of what a system is actually doing. That account is skill **posiwid-analysis**. This skill does not author `doc_type: forensic-analysis`.

## Conversational rules

1. One or two questions a turn. A phase is a conversation, not a form.
2. Stay in the current phase until the owner confirms the read-back.
3. Say which phase the turn is in.
4. The words he uses for the mechanism stay his through Phase 2. Filling a missing step during elicitation is a failure of this skill.
5. Labels are not truth. `kit-consistent` means a rank-1 file you opened supports the sentence. The owner still decides whether the sentence belongs in the post.
6. State the routing path when you cite a kit file: domain → INDEX question row → file.
7. Open the file on `main` or on the pull-request head before you cite it.

## Phases

| Phase | What the owner confirms before the next phase |
|-------|------------------------------------------|
| 1 Thesis | Audience, title and category candidates, intended date, and what must be true if the post is right |
| 2 Mechanism | The causal chain is his, the re-rate is recorded, and the gaps are harvested |
| 3 Claim ledger | He has heard which claims are unsupported, and he has accepted or redirected the research pass |
| 4 Research | Which returned material enters the post |
| 5 Outline | The section structure |
| 6 Draft | The draft text in chat matches the outline he confirmed |
| 7 Public safety | The checklist result, including any waiver he gave in the session |
| 8 Handoff | He says the post is ready |

### Phase 1 — Thesis capture

Ask, across turns, only what is still missing:

- Who the post is for.
- Title candidates and a category from the template list (Systems, Manufacturing, AI, Tools).
- The date the post should appear (`date` in front matter; America/New_York).
- What must be true if the post is right. That sentence is the load-bearing claim Phase 2 will probe.

Read the thesis back in a short card. Wait for his confirmation.

### Phase 2 — Mechanism probe

Ask for mechanism ("how does X produce Y"), not reasons ("why do you support it?").

1. State one causal claim: how X produces Y.
2. Ask for a private 1–7 rating of how well he understands that mechanism. The rating stays in the source log. It does not go in the post.
3. Ask him to walk the chain, one step at a time.
4. On a jump, ask "how does that step happen?"
5. Ask for a second 1–7 rating and record the change.
6. Harvest the gaps: missing links, hand-waving, and steps he cannot produce.

Do not supply the missing step. Do not cite a paper, a kit file, or a hypothesis as his chain. A stall is the signal to harvest the gap, then leave it for Phase 3. The facilitation workflow's mechanism check is the same move: [`references/facilitation-workflow.md`](../posiwid-analysis/references/facilitation-workflow.md) in skill posiwid-analysis.

### Phase 3 — Claim ledger

Turn the thesis and his chain into a ledger. Columns and the `unsupported` rules are [`references/claim-ledger.md`](references/claim-ledger.md).

`source_class` is exactly one of:

| Class | When |
|-------|------|
| `kit-consistent` | A rank-1 file you opened supports the sentence. Cite domain → INDEX question → file |
| `hypothesis` | The sentence is agent reasoning, or his step with no file behind it |
| `web` | An external source you fetched. Informative. Never company law |
| `conflict` | Two opened sources disagree. State both |
| `unsupported` | No opened source, or the only candidate is not citable as fact |

Before you leave this phase, tell him what is unsupported. Say it in the chat, as its own list, not as a footnote:

- A claim whose file you have not opened.
- A claim that rests on a Draft, a rank-2 note, or `agent_grounding: false`.
- A decision row cited as a fact. `DECISIONS.md` is HITL rationale. It is not grounding.
- A claim with no source at all.

Then propose a research pass: which gaps, which INDEX routes, which external sources. Ask whether to run it. A Draft or rank-2 note may be argued from only when the post labels it as a working concept. Until he accepts that label, the claim stays `unsupported` and stays out of the body.

### Phase 4 — Research pass

Go and get the information, then bring it back into the conversation. Update the ledger in the chat. Do not start the post file.

Kit facts, in this order:

1. Root README → domain INDEX → the rank-1 document. Max two hops.
2. Open that document before you cite it. An unopened path stays `unsupported`.

External facts:

- Fetch the page or the paper. Record the URL and the date retrieved in the ledger.
- Prefer the primary source (the paper, the standard, the official text) over a recap.
- Never invent a citation, a page number, a quotation, or a "retrieved" date.
- When a search comes back empty, say what you searched and that it was not found.
- Put counter-evidence next to the claim and set `source_class` to `conflict` when the opened sources disagree.
- Raise one adjacent idea when it would change the post, and ask whether it belongs. Leave it out of the outline until he says yes.
- A `web` row is informative. It is never company law. A rank-1 kit file wins over a web recap of the same point.

Blocked fetch: stop that source. Name the host and what the post needed from it. Do not switch tools to reach the same host. Other sources may continue. The handoff's Concerns section records the host.

Labels are still not truth after this pass. Read back what you would add, and ask which pieces he accepts.

### Phase 5 — Outline

Propose the section headings and, under each, the claims from the ledger that he accepted. One or two questions: what is missing, and what should come out. Stop. The prose waits until he confirms the structure.

### Phase 6 — Draft

Write only after the outline confirmation. Keep the draft in the conversation until the owner says it is ready. Do not file a `status: Draft` post in this repository (BLOG-D-06).

The body is public-ready on this first draft: the owner's voice, and it stands alone without the source log. Match the plain spoken style of the posts already on the blog. Do not imitate a template sentence.

The 1–7 ratings, the gap list, search notes, and waivers stay in the source log in chat. They do not appear in the post.

A short quotation from an academic paper is allowed when the post body credits the author and the work. Every other source stays under 15 words, counted on whitespace inside the quotation, unless he waives that cap in the session and the source log records the waiver.

### Phase 7 — Public-safety check

Run [`references/public-safety-checklist.md`](references/public-safety-checklist.md) on the draft. Show the owner the result.

Preview from this repository after the post is filed as ready:

```bash
node scripts/build-blog.mjs Workstreams/Blog/posts /tmp/blog
```

If `node` is absent, say the preview did not run and why. Do not claim a preview you did not run.

### Phase 8 — Handoff

Start this phase only when the owner says the post is ready. Until that sentence, no post file is written here.

1. Re-run the public-safety checklist.
2. Open a pull request: copy the post to `Workstreams/Blog/posts/`, set `status: Active` only on the owner's word, set `date`, add the INDEX row, add the activity-log entry. Flag the pull request as a publication (PUB-D-04) and `IRREVERSIBLE`.
3. The owner merges. This skill does not merge and does not enable auto-merge.

## Feedback loop

| Piece | This skill |
|-------|------------|
| Sensor | The published post, the Blog INDEX rows, the preview or the public build CI |
| Set point | The table below. One set |
| Comparator | A POSIWID diagnostic after every 5 posts published with this skill. A window with no such posts is not a pass |
| Effector | A failed expectation becomes one proposed decision row in `Workstreams/Blog/DECISIONS.md`, or a pull request that changes this skill |
| Owners | The owner is the HITL judge. The agent in the session writes the draft. Skill **verification** checks front matter, INDEX, and grounding flags. It does not judge claim truth |
| Evidence | The post body, the INDEX rows, and the preview or CI log. A `last_updated` bump, or any other date-only or whitespace edit, is not evidence |

| ID | Requirement | Metric |
|----|-------------|--------|
| BPC-E-01 | Every claim in the source log has exactly one `source_class` from the Phase 3 table | Count of claims with any other number of classes equals 0 |
| BPC-E-02 | The published body has no claim the source log marks `unsupported`, except a sentence the owner accepted that labels a Draft or rank-2 note as a working concept | Count of unlabeled unsupported claims in the published body equals 0 |
| BPC-E-03 | The public-safety checklist passes, or the source log records the owner's in-session waiver for each miss | Count of unwaived misses equals 0 |
| BPC-E-04 | A post this skill drafted sets `AI-Assisted: yes` | The field is `yes` |
| BPC-E-05 | A Draft post is never filed in this repository | Count of `status: Draft` posts this skill added here equals 0 |

An expectation fails when any sampled post misses its metric. The diagnostic lists each miss, or states that none failed. Adoption of a fix stays with the owner.

## Anti-patterns

- Starting a draft the owner did not ask for.
- Filling his mechanism during Phase 2.
- Treating a label or a decision row as truth.
- Citing a file you have not opened.
- Inventing a quotation, a URL, or a retrieval date.
- Writing the post file before he confirms the outline.
- Filing a Draft post in this repository.
- Setting `status: Active`, merging, or enabling auto-merge without the owner's word.
- Copying the source log, the 1–7 ratings, or a private repository link into the public post.
- Calling a date bump evidence that the skill met an expectation.
