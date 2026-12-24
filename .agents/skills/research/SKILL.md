---
name: research
description: >-
  Research a question and write a sourced draft. Use when the user says
  /research, asks to research or look up a manufacturing or technical
  question, or needs standards, citations, or a source hierarchy. Search
  this repo first. If a host is blocked or a source is paywalled, record
  the host and mark unknown values OPEN. Do not fill numbers from memory.
  Do not use for a blog post (blog-post-creation) or for settling a
  proposed decision (decision-review).
---

# Research

Write a sourced draft for one question. Search this repo first. Then use external sources in the order below. A value that was not in an opened source stays **OPEN**, with what would close it.

This file is the procedure. The draft it produces is a separate document: `status: Draft`, `agent_grounding: false`. Merging the pull request does not approve the draft and does not make it citable.

The three-step joint document is an example of the OPEN rule. Path: `Workstreams/Product_Lifecycle/Manufacturing_System_Design_Three_Step_Joint.md`. Clamp load, friction, and torque numbers stay open. Do not copy numbers from that file into a new draft unless an opened source states them.

## Hosts

| Host | What it reads |
|------|----------------|
| Cursor, Grok Build | This file. Invoke with `/research` or a research ask |
| Claude | [`.claude/skills/research/SKILL.md`](../../../.claude/skills/research/SKILL.md), which points here |
| Gemini, Antigravity | [`.agents/skills/research/SKILL.md`](SKILL.md) is canonical |
| Grok Bot | This file, when the bot is told to follow root `AGENTS.md` |

## When to use

- The user says `/research`, or asks to research, look up, compare sources, or write a sourced brief.
- A manufacturing or technical question needs a value from a standard, a paper, or an OEM document.

## When to leave it to another skill

- A blog post for blog.sisyphusdev.com stays in skill **blog-post-creation**.
- A POSIWID design or diagnostic stays in skill **posiwid-analysis**.
- Settling a `proposed` decision row stays in skill **decision-review**.

## 1. Intake

Restate these five items in the draft before searching. Ask one or two questions when the question, the scope, or the audience is ambiguous. When the ask is already specific, write the restatement and continue.

| Item | What to write |
|------|----------------|
| Research question | The user's question in one sentence, then a restatement in plain words |
| Scope | What the draft covers, and what it leaves out |
| Intended artifact | Repo path, `doc_type: record`, title states it is a research report |
| Audience | Who will read it. Default: the owner |
| Domain | The root [`README.md`](../../../README.md) row, then that domain's `INDEX.md` |

Route root README → domain INDEX → document. Max two hops. Do not search file bodies before that route.

## 2. Internal first

Finish the internal pass before opening an external source. Cite the repo path and the date the file was opened.

1. Read the domain `INDEX.md` question rows. Open each rank-1 target the question points at. A claim about this repo cites a file an INDEX row routes to at `authority_rank: 1`, and states the route: domain → INDEX question row → file.
2. Read a `status: Draft` file only as that draft. Say so next to the citation. Do not treat it as a source of numbers.
3. Open the domain `DECISIONS.md` to see whether a row already covers the question. Decision text is not a fact source. Do not add a row. A choice the research surfaces goes in **Open questions**. Do not mark a row adopted. Do not set `agent_grounding: true` on the draft or on any other file.
4. When the folder for the draft is not obvious, ask the owner which existing folder to use. Do not create a domain.

## 3. External source order

Use this order for manufacturing, plant operations, quality systems, occupational safety in production, and product realization. Prefer the primary source: the issuer's own text over a retelling.

1. Standards bodies and the public authorities named here: ISO, SAE, VDI/VDE, AIAG/VDA, NIOSH, OSHA.
2. Peer-reviewed and academic sources.
3. OEM and supplier technical documents.
4. Reputable trade references.
5. Everything else.

A trade article that retells a standard supports only the sentence the article itself states. The standard's table values stay OPEN until that standard is opened. Name the standard by number and title.

For a question outside manufacturing, use the same evidence rules. Prefer the primary source (the issuer, the paper, the dataset), then a secondary source.

## 4. Blocked or paywalled sources

The repo rule on blocked access still holds for the host that failed. One attempt on that host. Do not open the same host through another tool, a browser session, a proxy, or a copy of the blocked page.

An alternate legitimate route is a different document:

- The publisher's abstract or landing page.
- A standards preview that states the title, the number, and the scope.
- A university repository or a government host that publishes that document.
- The number and the title, with no clause text and no table value.

An unofficial full-text copy of a paywalled standard is not an alternate route.

A value stays **OPEN** when it is not in a page that was opened. Memory is not a source. The OPEN row names the document (number and title) or the test that would close it.

Record every blocked host in the draft and in the pull request **Concerns / deviations / findings** section: the host, what was needed, the alternate that was tried, and the result. If none were blocked, write `No blocked network fetch`.

## 5. Evidence

- Every factual claim has a citation: a repo path or a URL, plus the date that source was opened (`Accessed YYYY-MM-DD`).
- A quotation is one sentence, from a page that was opened.
- Keep three lists separate: **Findings** (what an opened source states), **Assumptions** (labeled as assumptions), **Open items** (unknown).
- A number appears only when the opened source states that number. Put the citation next to the number.
- A figure computed from cited inputs is an assumption. Show the inputs. If an input is missing, the result is OPEN.
- Do not invent a number, a tolerance, a clause, or a table cell.

## 6. Output

One Markdown file in the domain from intake. Dated records use `YYYY-MM-DD_<Domain>_<Topic>.md`. A living note uses `Topic_Name.md`. Front matter must load with `yaml.safe_load`. Quote any value that contains `: ` or starts with a YAML special character.

```yaml
---
title: "Research report — Short topic"
doc_type: record
status: Draft
contributed_by: Marc Dugas
last_updated: YYYY-MM-DD
agent_grounding: false
agent_maintenance: true
source: "What was opened. Blocked hosts, if any."
---
```

Routing files (`INDEX.md`, `README.md`, `AGENTS.md`, `DECISIONS.md`) stay `status: Active`. The research report stays `status: Draft`. The header rules are [`Persona/Artifact_Metadata_Standard.md`](../../../Persona/Artifact_Metadata_Standard.md).

### Draft sections

1. **Intake** — the five items from §1, including the domain route.
2. **Summary** — what is known, what is assumed, and what is OPEN. A few sentences.
3. **Findings** — factual claims, each with a citation and an access date. Internal paths first, then external sources in the §3 order.
4. **Assumptions** — each one labeled, with the cited inputs.
5. **Open items** — the OPEN table:

    | Item | Why it is open | What closes it |
    |------|----------------|----------------|
    | Name of the missing value | Which source was missing or blocked | Document number and title, or the test, that would close it |

6. **Blocked sources** — host, what was needed, alternate tried, result. Or `No blocked network fetch`.
7. **Proposed next steps** — open questions and proposed decisions. These are not decision rows. Do not number them as `*-D-NN`.
8. **Routing updates** — the domain INDEX question row and register row (date and description) added in the same pull request. If that domain README lists the documents, update it in the same pull request. Update a `*_Status.md` only when the research changes the live state that file records.
9. **Diagram** — optional. See below.

If the work will not finish in one pull request, add `Persona/Progress/PROGRESS_<Topic>.md` from [`Persona/Progress_Template.md`](../../../Persona/Progress_Template.md) and update it in every pull request of that work (PUB-D-16).

### Diagrams

When the topic is a system (parts and the relationships among them), a Mermaid diagram may be included. A source list does not need one.

Validate each diagram before the draft is done. Copy one fence into a temp `.mmd` file and render that file. `@mermaid-js/mermaid-cli` 12.2.0 (package bin `mmdc`) accepts `-i` and `-o`.

```bash
npx --yes @mermaid-js/mermaid-cli@12.2.0 -i /tmp/research-diagram.mmd -o /tmp/research-diagram.svg
```

Exit 0 means the diagram parsed. Delete the SVG. Do not commit an SVG or PNG.

Do not pass the draft Markdown as `-i`. Markdown input makes the CLI extract the fences, write SVG files beside the draft, and replace the fences with image links.

If Chromium will not start, retry once with a temp puppeteer config. The flag is `--puppeteerConfigFile`.

```bash
printf '%s\n' '{"args":["--no-sandbox","--disable-setuid-sandbox"]}' > /tmp/puppeteer-config.json
npx --yes @mermaid-js/mermaid-cli@12.2.0 -i /tmp/research-diagram.mmd -o /tmp/research-diagram.svg --puppeteerConfigFile /tmp/puppeteer-config.json
```

If the registry or the CLI is blocked, or Chromium still fails, record the host or the error in **Blocked sources** and leave a line under the fence: `Diagram not rendered.` Do not claim it was checked.

## 7. Done when

The pull request that saves the draft is finished when every line below is true. Write these lines in the pull request `done_when` section before the edits (PUB-D-14). The template is [`.github/pull_request_template.md`](../../../.github/pull_request_template.md).

- The draft has intake, summary, findings with citations and access dates, assumptions, an OPEN table, blocked sources, proposed next steps, and the routing updates.
- Unknown values are OPEN. No number was filled from memory.
- Front matter loads with `yaml.safe_load`. The report is `status: Draft` and `agent_grounding: false`. Routing files stay `status: Active`.
- `python3 scripts/check_front_matter.py` reports 0 errors.
- `python3 .cursor/scripts/readme_audit.py` exits 0.
- The pull request adds one new file in `Persona/Agent_Activity_Log/`, named `YYYY-MM-DD_HHMM_<agent>_<topic>.md` in America/New_York time (PUB-D-08, PUB-D-13). `python3 scripts/check_activity_entry.py <base-sha> <head-sha>` exits 0.
- The pull request states the rollback path (PUB-D-04). For this kind of change the path is `Revert this PR`.
- A system diagram that is included was rendered with `@mermaid-js/mermaid-cli` at exit 0, and the image file was not committed. A diagram that could not be rendered says `Diagram not rendered.`
- No decision row was added. Proposed decisions are open questions.
- The owner merges. The agent does not merge and does not enable auto-merge (PUB-D-04).

## Example invocation

Cursor or Grok Build:

```text
/research What does ISO 16047 specify for a torque/clamp-force test, and which numeric values stay OPEN if iso.org cannot be opened?
```

Audience: the owner. Artifact: a `status: Draft` research report in the domain the question routes to.
