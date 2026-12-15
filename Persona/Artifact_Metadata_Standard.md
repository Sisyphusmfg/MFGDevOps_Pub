---
title: Artifact Metadata Standard
doc_type: canonical-spec
domain: Persona
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---

# Artifact Metadata Standard

This is the metadata standard for this repository. Every artifact `.md` file starts with YAML front matter. This is version 2 of the header (PUB-D-18 through PUB-D-28, adopted by Marc Dugas on 2026-12-15). Non-markdown files (scripts, configs, images, JSON) get a register row in their domain `INDEX.md`.

`scripts/check_front_matter.py` is the `front-matter` check (PUB-D-22). It enforces this header on Markdown a pull request adds or changes. Untouched files that miss the new rules produce warnings. Paths the check treats as tooling, and merged activity-log entries, are named in that decision.

The map of where each machine-first rule lives is [`Machine_First_Guide.md`](Machine_First_Guide.md).

## Required keys

| Key | Values |
|-----|--------|
| title | Non-empty string. Required on every artifact (PUB-D-20). |
| doc_type | One value from the allowed list below. This is the only type field (PUB-D-19). |
| status | Draft, Proposed, Active, Open, Closed, Superseded, Archived (PUB-D-21) |
| last_updated | `YYYY-MM-DD`. Change it only when the file's content changes (PUB-D-27). |
| contributed_by | Who the file is attributed to. For Marc's artifacts: Marc Dugas |
| agent_grounding | `true` means agents may cite the file. `false` means they may not. |

## Optional keys

| Key | Values |
|-----|--------|
| agent_maintenance | `true` means agents may update this file |
| authority_rank | `1` means authoritative. A higher number means supporting. |
| domain | Domain folder name. Required on a routing file that is not at the repo root. Omitted at the repo root. |
| source | Where the content came from. Public sources only (PUB-D-03). |
| persona | Who the file is about |
| source_of_truth | `true` or `false` |

Keys are snake_case (PUB-D-18). These retired names are not used: `Contributed By`, `Last Updated`, `Document Type`, `Topic`, `Status`, `Persona`, `Source`, `Title`. `Document Type` and `Topic` are not keys. Put anything from them that the title does not already say into `title`. A key that is not in the tables above, and is not a retired name, may stay. A blog post also keeps `category`, `date`, `summary`, and optional `AI-Assisted`, as [`Post_Template.md`](../Workstreams/Blog/Post_Template.md) describes. Activity-log entries also carry `Agent`, `Timestamp`, `Pull Request`, `Decisions`, and optional `Agent Run` (PUB-D-26).

## doc_type

`readme-index`, `canonical-spec`, `posiwid-design`, `procedure`, `checklist`, `forensic-analysis`, `decisions-log`, `record`, `update-request`, `agent-instructions`, `technology_brief`, `pfmea`, `facilitation-draft`, `supernote_daily_notes`, `goal-engagement`, `goal-proposal`, `session-log`, `engineering-design`, `executive-output`, `spec-planned-update`, `decision-record` (PUB-D-24).

## status

`status` is one of Draft, Proposed, Active, Open, Closed, Superseded, Archived. Decision-row status is a different vocabulary: `proposed`, `adopted`, `superseded`, `rejected` (PUB-D-10). Do not use the decision-row words in this header.

When a file is migrated, `approved` and `Approved` map to Active, `Adopted` maps to Active, `Published` maps to Active, `Idea` maps to Draft, `Inbox` maps to Open, and the lowercase forms of the seven values map to the capitalized form (PUB-D-25). That map does not change `agent_grounding`. A live blog post uses `status: Active` (BLOG-D-11). The site renders that post's `title` as the headline.

## Routing files

`AGENTS.md`, `INDEX.md`, `DECISIONS.md`, and `README.md` are always `status: Active` (PUB-D-23). Copy the block that matches the filename. `domain` is omitted when the file sits at the repo root. Elsewhere, `domain` is the existing value, or the domain folder name when the file has none: the folder under `Workstreams/`, otherwise the first path segment.

### README.md

`doc_type` is `readme-index`. `agent_grounding` is `true`.

```yaml
---
title: "[Domain] — Overview"
doc_type: readme-index
domain: "[Domain]"
status: Active
contributed_by: Marc Dugas
last_updated: YYYY-MM-DD
agent_grounding: true
agent_maintenance: true
---
```

### INDEX.md

`doc_type` is `readme-index`. `agent_grounding` is `true`.

```yaml
---
title: "[Domain] — Domain Index"
doc_type: readme-index
domain: "[Domain]"
status: Active
contributed_by: Marc Dugas
last_updated: YYYY-MM-DD
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---
```

### DECISIONS.md

`doc_type` is `decisions-log`. `agent_grounding` is `false`.

```yaml
---
title: "[Domain] — Decisions Log"
doc_type: decisions-log
domain: "[Domain]"
status: Active
contributed_by: Marc Dugas
last_updated: YYYY-MM-DD
agent_grounding: false
agent_maintenance: true
---
```

### AGENTS.md

`doc_type` is `agent-instructions`. `agent_grounding` is `false`.

```yaml
---
title: "[Domain] — Agent Instructions"
doc_type: agent-instructions
domain: "[Domain]"
status: Active
contributed_by: Marc Dugas
last_updated: YYYY-MM-DD
agent_grounding: false
agent_maintenance: false
---
```

## YAML quoting

Front matter must load with a standard YAML parser (`yaml.safe_load`). Wrap every value that contains `: ` (colon, then a space), or that starts with a YAML special character, in double quotes. Special starts include `:`, `*`, `&`, `!`, `%`, `@`, a backtick, `{`, `}`, `[`, `]`, `,`, `?`, `|`, `>`, `'`, `"`, and `#`. A block scalar (`|` or `>`) is also valid. Escape a double quote inside a double-quoted value as `\"`.

Bad:

```yaml
summary: Owners (2026-09-22): two people
```

Good:

```yaml
summary: "Owners (2026-09-22): two people"
```

## File naming

- Dated records: `YYYY-MM-DD_<Domain>_<Topic>.<ext>`, e.g. `2026-11-22_SisyphusdevSite_FirstDeploy.md`.
- Living documents: `Topic_Name.md`, with no date.
- Decision IDs: `<DOMAIN>-D-NN` (e.g. `PUB-D-01`, `SDEV-D-01`). Open items: `<DOMAIN>-OI-NN`.
- Superseded versions are not copied. Git history keeps every version (PUB-D-17). A retired file is deleted in a pull request or marked `status: Superseded`.

## Migration

A migration changes front matter only. Bytes after the closing fence stay as they are (PUB-D-27). On a non-routing file, `agent_grounding` is kept, and a missing value becomes `false`. It is not flipped from `false` to `true`. Routing files take the fixed values above. `last_updated` comes from the existing date, otherwise the date of the latest commit that touched the file. `contributed_by` comes from the existing value, otherwise Marc Dugas. When a file has no title, the title is the first level-1 heading, otherwise the filename stem (PUB-D-20).

Merged files in `Persona/Agent_Activity_Log/` are not rewritten (PUB-D-26). `CLAUDE.md`, `GEMINI.md`, and `.github/pull_request_template.md` are host or GitHub stubs, not artifacts. Kit under `.cursor/`, `.agents/`, and `.claude/` is not bulk-migrated. A skill or template that tells an agent how to write a file emits this header (PUB-D-28).

## Public-only content (PUB-D-03)

- No GitHub link to a `Sisyphusmfg` repository other than `MFGDevOps_Pub`.
- No internal names, people, suppliers, customer or part numbers, or business figures.
- `source` may name public sources only.

## Never stored

Passwords, passphrases, API keys or tokens, connection strings with credentials, SSNs, government ID numbers, and bank, card, account, ERP or customer account numbers.
