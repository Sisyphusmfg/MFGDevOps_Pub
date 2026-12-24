---
name: writing-agent-docs
description: >-
  Write or audit docs an agent reads (AGENTS.md, skills, always-apply
  rules). Lead with the action, keep each rule in one canonical file,
  point elsewhere, keep always-read files small, and prefer a failing
  check over repeated prose. Mark sections keep, pointer, or duplicate.
  Do not use to settle a decision row (decision-review) or to check a
  save (verification).
---

# Writing agent docs

Write the action first. Put each rule in one file. Point to that file from everywhere else. Keep files that are read on every task short. Prefer a check that can fail a pull request over a paragraph that repeats a rule.

## When to use

- You are writing or editing `AGENTS.md`, a skill, an always-apply rule, or any other doc an agent is told to read.
- You are auditing one of those files for size or for copied rules.

## When to leave it to another skill

- Adding, citing, or superseding a `*-D-NN` row: skill **decision-review**.
- After a save: skill **verification**.
- README register drift: skill **readme-sync**.

## Hosts

| Host | What it reads |
|------|----------------|
| Cursor, Grok Build | This file |
| Claude | [`.claude/skills/writing-agent-docs/SKILL.md`](../../../.claude/skills/writing-agent-docs/SKILL.md), which points here |
| Gemini, Antigravity | Canonical copy is this file in `.agents/skills/` |
| Grok Bot | This file when the bot is told to open it |

## What to write

1. The first lines say what the agent must do, in the order it must act.
2. Explain a rule in one canonical file. Name that file. Any other file gets one pointer: the path, and when to open it.
3. Do not copy the rule's sentences into a second file. A second copy will drift.
4. If the agent does not need the text on every task, it does not belong in full in an always-read file. Always-read files in this repo are root `AGENTS.md`, always-apply rules under `.cursor/rules/`, and each domain `AGENTS.md`.
5. Prefer a check that fails the pull request. Existing checks of that shape are `.github/workflows/activity-log-entry.yml`, `.github/workflows/secret-scan.yml`, `.github/workflows/public-link-check.yml`, `.github/workflows/decision-id-collision.yml`, and `scripts/check_front_matter.py`. Do not restate those checks here. Open the workflow or the script.

A system is explained in one README, and other READMEs link to it (PUB-D-33). The README split is PUB-D-29 through PUB-D-33 in [`Persona/DECISIONS.md`](../../../Persona/DECISIONS.md). Open that file. Do not paste the rows. Decision text is not a fact source.

Routing files stay `status: Active` (PUB-D-23). The field list and YAML quoting live in [`Persona/Artifact_Metadata_Standard.md`](../../../Persona/Artifact_Metadata_Standard.md). Do not copy them into a skill.

## Auditing

Mark every heading. Open the file you name before you name it. Measure size with `wc -c`. Do not estimate.

| Mark | Meaning |
|------|---------|
| keep | The agent needs this text on a typical task, and this file is the canonical copy |
| pointer | A canonical file already holds the detail. Leave a short pointer |
| duplicate | The same rule text is already in the canonical file. Remove this copy and point |

Do not edit root `AGENTS.md` unless the task says to edit that file. The owner owns that edit.
