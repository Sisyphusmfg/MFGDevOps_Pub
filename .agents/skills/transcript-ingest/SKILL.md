---
name: transcript-ingest
description: >-
  Download a meeting transcript (Otter.ai or an Otter export zip), write the
  meeting note, and write one Draft POSIWID analysis per discussion category.
  Agents may quote the transcript for what was said. Expectations stay in
  published documents. The owner decides whether each POSIWID file is
  grounding. Do not use for a blog post (blog-post-creation) or for a
  sourced research draft (research).
---

# Transcript ingest

Save a downloaded meeting and turn it into a note plus one Draft POSIWID file per discussion category. File the result in the domain the question routes to. If no domain fits, put it in `Inbox/` and say so. Do not invent a new domain.

## Download

Prefer Otter when the meeting is in the connected account.

1. `otter_search` to find the meeting.
2. `otter_fetch` with the meeting id. An `https://otter.ai/u/{id}` link is only an id. Do not pass the URL.
3. If the owner drops an export zip, read `*_transcript.txt` and `*_summary.txt`.

Do not invent a speaker's name. A label such as `Speaker 1` stays unnamed.

## Save

One folder: `<domain>/YYYY-MM-DD_Short_Title/`.

- `transcript.md` — the download, with the v2 header in [`Persona/Artifact_Metadata_Standard.md`](../../../Persona/Artifact_Metadata_Standard.md). `status: Active`. `agent_grounding: false`. `doc_type: record`.
- `note.md` — the map of the conversation. `agent_grounding: false`. Sections, in order:
  - **Topic** — one title
  - **Overview** — a short paragraph of what was discussed
  - **Topic overviews** — one subsection per category, a short paragraph plus the points that belong to it
  - **Outline** — the same categories as a heading outline
  - **Action items** — when the source has them
- `POSIWID_<Category>.md` — one file per category in the note.

Otter's summary is a check while writing the note. It is not a second authority. Quotes that support a claim come from the transcript, with speaker and timestamp.

Register every new markdown file on that domain's `INDEX.md`. The POSIWID rows are rank 1 for the recorded observation and gap. Their front matter stays `agent_grounding: false` until the owner decides.

Only analyses that are fine to publish belong in this repository (POS-D-05). If the meeting cannot be written without internal names, people, suppliers, part numbers, or business figures, do not file it here.

## POSIWID draft

Follow the diagnostic shape in root `AGENTS.md` and the template in [`.agents/skills/posiwid-analysis/references/analysis-template.md`](../posiwid-analysis/references/analysis-template.md).

Front matter: `title` names the category, `doc_type: forensic-analysis`, `status: Draft`, `agent_grounding: false`, `authority_rank: 1`.

Sections:

1. **What the system is doing.** What the transcript shows, with speaker and timestamp. This is observed speech, not an approved spec.
2. **Expectations.** Look up a published document through the root README, then that domain's INDEX. Cite one only when the INDEX routes it at rank 1 and the file's `agent_grounding` is true. If none exists, write that the expectation is not in this transcript and not in a published document yet.
3. **Gaps.** The difference between section 1 and section 2.
4. **Changes.** Proposals only. They are not adopted.
5. **Measurable change.** Fill it only when the transcript or the published document gives a baseline, a target, and a way to check. Otherwise write that it is not stated.

Do not set `agent_grounding: true`. The owner does that on the file when he decides.

## Stop unless asked

Do not, in the same save, write any of these unless the owner asked for that product:

- A summary to share. If asked, a new file in this domain, with no private repository links.
- A presentation. An outline only, unless he asks for a slide deck.
- A specification edit. Candidate edits only. Do not edit a rank-1 spec from the transcript alone.
- A sisyphusdev post. Follow skill **blog-post-creation**. A draft is not filed in this repository (BLOG-D-06).

## Pull request

One activity-log entry. Rollback is revert. The owner merges. Do not enable auto-merge.
