---
title: Machine-First Guide
doc_type: canonical-spec
domain: Persona
status: Active
contributed_by: Marc Dugas
last_updated: 2027-01-02
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---

# Machine-First Guide

This guide says where each machine-first rule for this repository lives. Marc Dugas approved it for agent grounding on 2026-12-15 (PUB-D-34). Open the file a section names before treating a sentence as the rule.

## Purpose and authority order

Use sources in this order:

1. The file that states the rule. An adopted row in the owning [`DECISIONS.md`](DECISIONS.md) is the approval record. Route: root [`README.md`](../README.md) → that domain's `INDEX.md` → the decisions file. Answering agents do not cite `DECISIONS.md`. Decision text stays in that file.
2. [`Artifact_Metadata_Standard.md`](Artifact_Metadata_Standard.md) for front matter (PUB-D-18 through PUB-D-28).
3. [`Machine_First_Method.md`](Machine_First_Method.md) for how a domain is organized (PUB-D-12).
4. Root [`AGENTS.md`](../AGENTS.md) for what an agent does on a typical task.

## Four-file domain model

Every domain has four files (PUB-D-04, PUB-D-12). Routing files stay `status: Active` (PUB-D-23). The fixed header for each filename is in [`Artifact_Metadata_Standard.md`](Artifact_Metadata_Standard.md).

| File | Role |
|------|------|
| `README.md` | Human onboarding. The root README says what the repository is and routes to each domain (PUB-D-31). Each domain README explains how that domain works (PUB-D-32). Agents may cite it for that explanation. Question routing stays in `INDEX.md`. |
| `INDEX.md` | The routing table. Question → document, then the on-disk register. |
| `DECISIONS.md` | Human-in-the-loop rationale. Answering agents do not ground on it. |
| `AGENTS.md` | Agent behavior for that domain. It points at root `AGENTS.md`. |

README roles (PUB-D-29 through PUB-D-33):

| ID | Rule |
|----|------|
| PUB-D-29 | This repository's explanation lives in its READMEs. |
| PUB-D-30 | "The README" means the root README and each domain README. |
| PUB-D-31 | The root README says what the repository is and routes to each domain. It does not replace the two-hop route. |
| PUB-D-32 | Each domain README explains how that domain works. |
| PUB-D-33 | Each system is explained in exactly one README. Other READMEs link to it. |

A README does not name or link any `Sisyphusmfg` repository other than `MFGDevOps_Pub` (PUB-D-03).

## README drift prevention

Marc Dugas adopted these controls on 2027-01-02. His words: "Implement the updated standard in the rest of my active GitHub repositories."

| ID | Rule |
|----|------|
| PUB-D-48 | `LIVE_SCOPES` in [`.cursor/scripts/readme_audit_pub.py`](../.cursor/scripts/readme_audit_pub.py) is the single canonical live-domain list. |
| PUB-D-49 | Root [`AGENTS.md`](../AGENTS.md) § Domains points at `LIVE_SCOPES`. It does not repeat the domain list from the root README. |
| PUB-D-50 | The root README and each live domain README do not hard-code a decision ceiling. |
| PUB-D-51 | The root README and each live domain README do not duplicate an `INDEX.md` register. The root README still routes to each domain (PUB-D-31). |
| PUB-D-52 | `python3 .cursor/scripts/readme_audit_pub.py --live-only` requires 0 missing and 0 unregistered files in the live domains and in `scripts/`. |
| PUB-D-53 | The same command flags a stale decision ceiling on the root README and each live domain README. |
| PUB-D-54 | `--base <ref>` fails when a substantively changed Markdown file has an INDEX row date older than its `last_updated`. A header-only edit that leaves `last_updated` unchanged is exempt. |
| PUB-D-55 | `--base <ref>` fails when a changed registered non-Markdown file has an INDEX row date older than the pull-request date. |
| PUB-D-56 | This guide records the controls above. |

CI runs the audit and its unit tests in [`.github/workflows/agent-kit-audit.yml`](../.github/workflows/agent-kit-audit.yml). Print the live list with `python3 .cursor/scripts/readme_audit_pub.py --print-scopes`.

## Routing

Start at the root README, then the domain INDEX, then the document (root [`AGENTS.md`](../AGENTS.md) § Routing order). Do not search file bodies before that route. Two hops at most.

An INDEX row routes. Grounding and approval notes stay in the file's front matter and in `DECISIONS.md`.

A new file gets a register row on its domain INDEX. When a file changes, update that row's date and description (root [`AGENTS.md`](../AGENTS.md) § Hard rules).

## Front matter

The field list, the allowed `doc_type` values, the routing-file blocks, and the YAML quoting rule are [`Artifact_Metadata_Standard.md`](Artifact_Metadata_Standard.md). A skill or template that tells an agent how to write a file emits that header (PUB-D-28).

Required keys (PUB-D-18, PUB-D-20): `title`, `doc_type`, `status`, `last_updated` (`YYYY-MM-DD`), `contributed_by`, `agent_grounding`. Keys are snake_case. `doc_type` is the only type field (PUB-D-19).

`status` is one of Draft, Proposed, Active, Open, Closed, Superseded, Archived (PUB-D-21). That list is the artifact header. Decision-row status is a different vocabulary (PUB-D-10).

Routing files are always `status: Active` (PUB-D-23). `README.md` and `INDEX.md` are `doc_type: readme-index` and `agent_grounding: true`. `DECISIONS.md` is `decisions-log` and `agent_grounding: false`. `AGENTS.md` is `agent-instructions` and `agent_grounding: false`. `domain` is omitted at the repo root.

Change `last_updated` only when the file's content changes (PUB-D-27). A header-only migration keeps the previous date.

[`../scripts/check_front_matter.py`](../scripts/check_front_matter.py) fails a pull request when Markdown it adds or changes misses a required key or uses a value that is not allowed (PUB-D-22). Untouched files that miss the rules warn. The job is `front-matter` in [`.github/workflows/front-matter-yaml.yml`](../.github/workflows/front-matter-yaml.yml).

## Writing a standard or specification

Copy [`Standards_Framework_Template.md`](Standards_Framework_Template.md). The skeleton is a POSIWID summary (Expectations, Expected Outputs, Output Control), Functional Requirements, Change Log, and Appendix. A new copy starts as Draft until Marc approves it.

## Decisions

Open the domain `DECISIONS.md` before citing a row. The index names the file. The file is the decision. Answering agents still do not ground on it. How decisions are managed is [`Decision_Management_Specification.md`](Decision_Management_Specification.md) (PUB-D-47).

PUB-D-10 set the table to Date, Decision, Rationale, Status, Superseded by. Decision status is `proposed`, `adopted`, `superseded`, or `rejected`. `Superseded by` holds the replacing ID only when status is `superseded`.

PUB-D-11: each row holds one decision. To replace part of a row, split that part out first and mark it `superseded`.

Agents assign the next free ID and check open pull requests so two branches do not take the same number. Marc adopts or rejects. An agent records what he said.

A new decision row carries a Relationships field at the end of the Rationale cell (PUB-D-38). The field is separated from the rest of the rationale by the last `<br>Relationships:` in that cell. Write either `Relationships: relies-on=<ids>; amends=<ids>; split-from=<ids>; separate-from=<ids>; history=<ids>.` or `Relationships: none.` The five kinds are `relies-on`, `amends`, `split-from`, `separate-from`, and `history` (PUB-D-39). Replacement stays only in `Superseded by` (PUB-D-40). The field stores the canonical decision ID (PUB-D-41). A reliance flag stays advisory (PUB-D-42). The format check stays advisory (PUB-D-46). When a row is superseded or rejected, list the rows that rely on it or amend it (PUB-D-43). Later consumers store typed relationships from the field (PUB-D-44). Existing rows are rewritten only for a review set after Marc reviews that case (PUB-D-45). The grammar is §2.2 of the specification.

## Pull request lifecycle

Write `done_when` in the pull request body before the work (PUB-D-14). The template is [`.github/pull_request_template.md`](../.github/pull_request_template.md). Each line is something a reviewer can check.

Rollback is PUB-D-04. State how to undo the change and what the undo restores. For most pull requests the path is `revert this PR`. A change that cannot be undone is flagged `IRREVERSIBLE` with the reason and the risk. That change needs Marc's explicit approval. Agents do not merge it.

One activity-log entry travels in the same pull request (PUB-D-08, PUB-D-13). Before acting, read the newest 20 files by name in [`Agent_Activity_Log/`](Agent_Activity_Log/). The entry format is PUB-D-26 and the copy block in [`Agent_Activity_Log.md`](Agent_Activity_Log.md). [`.github/workflows/activity-log-entry.yml`](../.github/workflows/activity-log-entry.yml) fails a pull request with no new valid entry file. A merged entry is not edited. A correction is a new file.

Marc merges every pull request (PUB-D-04). Agents do not merge, do not enable auto-merge, and do not force-push. A direct push to `main` is refused (PUB-D-07).

CI jobs that enforce a row:

| Workflow | Job | Adopted row |
|----------|-----|-------------|
| [`.github/workflows/front-matter-yaml.yml`](../.github/workflows/front-matter-yaml.yml) | `front-matter` | PUB-D-22 |
| [`.github/workflows/activity-log-entry.yml`](../.github/workflows/activity-log-entry.yml) | `activity-entry` | PUB-D-13 |
| [`.github/workflows/secret-scan.yml`](../.github/workflows/secret-scan.yml) | `secret-scan` | PUB-D-15 |
| [`.github/workflows/public-link-check.yml`](../.github/workflows/public-link-check.yml) | `check` | PUB-D-03 |
| [`.github/workflows/agent-kit-audit.yml`](../.github/workflows/agent-kit-audit.yml) | `audit` | PUB-D-52, PUB-D-53, PUB-D-54, PUB-D-55 |

## Housekeeping

| Topic | Where the rule lives |
|-------|----------------------|
| No `Archive/` or `archive/` folders. Old versions stay in git history. Standing comes from front matter and INDEX `authority_rank`. | PUB-D-17 |
| Work that spans sessions keeps `Persona/Progress/PROGRESS_<Topic>.md`. Read active progress files before starting. | PUB-D-16. Template: [`Progress_Template.md`](Progress_Template.md). |
| No secrets in any file. | PUB-D-15. Job `secret-scan`. |
| GitHub `Sisyphusmfg/MFGDevOps_Pub` branch `main` is the write path. | PUB-D-01. Procedure: root [`AGENTS.md`](../AGENTS.md). |
| Projects here are written for a public reader. | PUB-D-02, PUB-D-03. |

## Skills

These skills operate the model above. One-line purpose is the skill's own description. Open the skill before following it. `.agents/` is canonical. `.cursor/` and `.claude/` point at it.

| Skill | What it does | Path |
|-------|----------------|------|
| machine-first-scaffold | Scaffolds a folder into INDEX, DECISIONS, AGENTS, and README. | [`.agents/skills/machine-first-scaffold/SKILL.md`](../.agents/skills/machine-first-scaffold/SKILL.md) |
| machine-first-github-repo-authoring | Pre-PR checklist: front matter, titles, INDEX registration, activity log, and checks. | [`.agents/skills/machine-first-github-repo-authoring/SKILL.md`](../.agents/skills/machine-first-github-repo-authoring/SKILL.md) |
| decision-review | Walks `proposed` rows with the owner and records the choice the owner made. | [`.agents/skills/decision-review/SKILL.md`](../.agents/skills/decision-review/SKILL.md) |
| goal-execution, goal-plan, goal-checkin, goal-review, goal-close | The steps of a goal. | [`../Workstreams/Goal_Agent/INDEX.md`](../Workstreams/Goal_Agent/INDEX.md) |
| posiwid-analysis, posiwid-measurement-simulator | POSIWID modes, and predicting the result of a change. | [`../Workstreams/POSIWID_Analysis/INDEX.md`](../Workstreams/POSIWID_Analysis/INDEX.md) |
