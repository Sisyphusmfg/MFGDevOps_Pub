---
title: Persona — Domain Index
doc_type: readme-index
domain: persona
status: Active
contributed_by: Marc Dugas
last_updated: 2027-01-02
agent_grounding: true
agent_maintenance: true
authority_rank: 1
source_of_truth: true
---

# Persona — Domain Index

Repo-wide rules for `MFGDevOps_Pub`: the methods that agents follow (POSIWID and the goal agent), the metadata standard, decisions that apply to the whole repo, and the shared agent activity log.

## Document Control

| Field | Value |
|-------|-------|
| Authority | Domain INDEX — canonical routing |
| Owner | Marc Dugas |
| Last Updated | 2027-01-02 |

## Question → authoritative document

| If the question is about… | Authoritative document | Rank |
|---------------------------|------------------------|------|
| How to run POSIWID work: origin, five questions, design executable, two-container facilitation, root expectations, diagnostic executable and loop, constant-failure test, simulations, sources | [`POSIWID_Method_Reference.md`](POSIWID_Method_Reference.md) *(Draft)* | 1 |
| Which POSIWID files (diagnostics, designs, drafts, simulations) an agent may cite | [`POSIWID_Diagnostic_Grounding.md`](POSIWID_Diagnostic_Grounding.md) | 1 |
| How AI manages goals: gates, AI rules, limits, pace and health, reviews, closing | [`POSIWID_Design_Goal_Agent.md`](POSIWID_Design_Goal_Agent.md) *(Draft)* | 1 |
| How machine-first works: domains, the four files, two-hop routing, authority, the decision table, keeping it true | [`Machine_First_Method.md`](Machine_First_Method.md) | 1 |
| Where each machine-first rule lives, including README drift prevention | [`Machine_First_Guide.md`](Machine_First_Guide.md) | 1 |
| How to scaffold a new domain | [`../.agents/skills/machine-first-scaffold/SKILL.md`](../.agents/skills/machine-first-scaffold/SKILL.md) | 1 |
| How to rewrite English into ASD-STE100, including Practical mode at about 80% compliance | [`../.agents/skills/asd-ste100/SKILL.md`](../.agents/skills/asd-ste100/SKILL.md) | 1 |
| How to author a new shared skill, and how to evaluate one | [`../.agents/skills/create-auditable-skill/SKILL.md`](../.agents/skills/create-auditable-skill/SKILL.md) · [`../scripts/skill_eval/Skill_Eval_Harness.md`](../scripts/skill_eval/Skill_Eval_Harness.md) | 1 |
| How to research a question and write a sourced draft | [`../.agents/skills/research/SKILL.md`](../.agents/skills/research/SKILL.md) | 1 |
| How to verify a save, and how to sync README and INDEX registers | [`../.agents/skills/verification/SKILL.md`](../.agents/skills/verification/SKILL.md) · [`../.agents/skills/readme-sync/SKILL.md`](../.agents/skills/readme-sync/SKILL.md) | 1 |
| Front matter, file naming, decision IDs, and what may be published | [`Artifact_Metadata_Standard.md`](Artifact_Metadata_Standard.md) | 1 |
| Why this repo exists, the public-only rule, who merges, where methods live, the grounding rule | [`DECISIONS.md`](DECISIONS.md) PUB-D-01 to PUB-D-07 *(HITL — not for grounding)* | — |
| How to keep the state of work that spans more than one session (PROGRESS files) | [`Progress_Template.md`](Progress_Template.md) | 1 |
| How to author a new standard: POSIWID expectations, outputs, controls, requirements, and change log | [`Standards_Framework_Template.md`](Standards_Framework_Template.md) | 1 |
| How decisions are managed: lifecycle, row metadata, and relationship kinds | [`Decision_Management_Specification.md`](Decision_Management_Specification.md) | 1 |
| What an agent did recently | [`Agent_Activity_Log.md`](Agent_Activity_Log.md) (format and entries before 2026-11-24) → newest entries are the last files in `Agent_Activity_Log/` | — |

## Document register (on-disk)

| File | Date | authority_rank | Description |
|------|------|----------------|-------------|
| [`INDEX.md`](INDEX.md) | 2027-01-02 | 1 | This file — domain router |
| [`README.md`](README.md) | 2026-12-29 | — | Human onboarding |
| [`AGENTS.md`](AGENTS.md) | 2026-12-15 | — | Domain agent instructions |
| [`DECISIONS.md`](DECISIONS.md) | 2027-01-02 | — | HITL *(not for grounding)*. Repo-wide decisions, including README drift prevention (PUB-D-48 onward) |
| [`POSIWID_Method_Reference.md`](POSIWID_Method_Reference.md) | 2026-12-15 | 1 | POSIWID method, credited to Stafford Beer (*The Heart of Enterprise*, 1979): background, five questions, design executable with mechanism check, two-container facilitation, root expectations, prompt swaps, diagnostic executable and loop, constant-failure test, diagnostic sequence, adoption, simulations, common mistakes, sources. Moved from Workstreams/POSIWID_Analysis and expanded (PUB-D-05). Draft, `agent_grounding: false` |
| [`POSIWID_Diagnostic_Grounding.md`](POSIWID_Diagnostic_Grounding.md) | 2026-12-15 | 1 | Which POSIWID files can be cited: diagnostics true by default, designs after approval, drafts and simulations never (PUB-D-06) |
| [`POSIWID_Design_Goal_Agent.md`](POSIWID_Design_Goal_Agent.md) | 2026-12-15 | 1 | POSIWID design of the goal agent: expectations, outputs, gates, AI rules, limits and cadence, goal parts, pace and health, reviews, closing, measurable change, where it is carried out. Replaces Workstreams/Goal_Agent/Goal_Method_Reference.md (PUB-D-05). Draft, `agent_grounding: false` |
| [`Machine_First_Method.md`](Machine_First_Method.md) | 2026-12-15 | 1 | Machine-first method: domains, four files, two-hop routing, front matter, authority, decision table, keeping it true (PUB-D-12). README is citable for what the folder is; question routing stays in INDEX (PUB-D-23) |
| [`Machine_First_Guide.md`](Machine_First_Guide.md) | 2027-01-02 | 1 | Where each machine-first rule lives, including how to write a standard from the framework template, the decision management specification, the Relationships field on a new decision row, the GitHub repo-authoring skill, and README drift prevention. `status: Active`, `agent_grounding: true` (PUB-D-34, PUB-D-56) |
| [`Artifact_Metadata_Standard.md`](Artifact_Metadata_Standard.md) | 2026-12-15 | 1 | Version 2 header: snake_case keys, seven status values, fixed routing-file headers (PUB-D-18 through PUB-D-28) |
| [`Agent_Activity_Log.md`](Agent_Activity_Log.md) | 2026-12-15 | — | Agent log format (PUB-D-26) and the entries written before 2026-11-24 (PUB-D-09). New entries are one file each in `Agent_Activity_Log/` (PUB-D-08). Merged entry files keep their header. `agent_grounding: false`. |
| [`Progress_Template.md`](Progress_Template.md) | 2026-12-15 | 1 | Progress file template and rules for work that spans sessions (PUB-D-16). Active files in `Progress/` are registered here when created |
| [`Standards_Framework_Template.md`](Standards_Framework_Template.md) | 2026-12-25 | 1 | Reusable skeleton for a new standard: version 2 header, POSIWID expectations, outputs, controls, requirements, change log, and appendix. Active, `agent_grounding: true` (approved by Marc Dugas on 2026-12-25) |
| [`Decision_Management_Specification.md`](Decision_Management_Specification.md) | 2026-12-29 | 1 | DMS-001: how decision rows are proposed, numbered, adopted, superseded, split, and reviewed, and the Relationships field on a new row. Active, `agent_grounding: true` (PUB-D-47) |
| [`Progress/PROGRESS_Purpose_Accounts.md`](Progress/PROGRESS_Purpose_Accounts.md) | 2026-12-15 | — | Active: accounts and saved work for purpose.sisyphusdev.com (SDEV-D-14) |

## Agent layer register (outside this folder, owned here)

| File | Date | authority_rank | Description |
|------|------|----------------|-------------|
| [`../.agents/skills/machine-first-scaffold/SKILL.md`](../.agents/skills/machine-first-scaffold/SKILL.md) | 2026-11-25 | 1 | Repository scaffolding for a new domain, applying `Machine_First_Method.md` (PUB-D-12). Pointers in `.claude/skills/` and `.cursor/skills/` |
| [`../.agents/skills/machine-first-scaffold/references/templates.md`](../.agents/skills/machine-first-scaffold/references/templates.md) | 2026-12-15 | 1 | Templates for INDEX, DECISIONS, AGENTS and README |
| [`../.agents/skills/machine-first-scaffold/references/posiwid-design-handoff.md`](../.agents/skills/machine-first-scaffold/references/posiwid-design-handoff.md) | 2026-12-24 | 1 | POSIWID design handoff when scaffolding an operated domain |
| [`../.agents/skills/create-auditable-skill/SKILL.md`](../.agents/skills/create-auditable-skill/SKILL.md) | 2026-12-24 | 1 | Author a shared skill with an intent contract, fallbacks, and a seed test manifest |
| [`../.agents/skills/research/SKILL.md`](../.agents/skills/research/SKILL.md) | 2026-12-24 | 1 | Research a question and write a sourced draft; unknown values stay OPEN |
| [`../.agents/skills/verification/SKILL.md`](../.agents/skills/verification/SKILL.md) | 2026-12-24 | 1 | Post-save front matter, INDEX, and grounding checks |
| [`../.agents/skills/readme-sync/SKILL.md`](../.agents/skills/readme-sync/SKILL.md) | 2026-12-24 | 1 | Sync README and INDEX registers with on-disk files |
| [`../.agents/skills/decision-review/SKILL.md`](../.agents/skills/decision-review/SKILL.md) | 2026-12-24 | 1 | Walk the owner through proposed decision rows |
| [`../.agents/skills/decision-briefing-and-routing/SKILL.md`](../.agents/skills/decision-briefing-and-routing/SKILL.md) | 2026-12-24 | 1 | Brief open decisions in plain English |
| [`../scripts/skill_eval/Skill_Eval_Harness.md`](../scripts/skill_eval/Skill_Eval_Harness.md) | 2026-12-24 | 1 | Skill evaluation harness: static checks, link checks, and fixture self-test |
| [`../scripts/check_decision_id_collisions.py`](../scripts/check_decision_id_collisions.py) | 2026-12-24 | 1 | Fails a pull request that reuses a decision ID |
| [`../.cursor/scripts/readme_audit.py`](../.cursor/scripts/readme_audit.py) | 2026-12-24 | 1 | INDEX register and grounding audit |
| [`../.cursor/scripts/readme_audit_pub.py`](../.cursor/scripts/readme_audit_pub.py) | 2027-01-02 | 1 | Canonical `LIVE_SCOPES` list, live-only register audit, README decision-ceiling check, and INDEX date freshness check (PUB-D-48, PUB-D-52, PUB-D-53, PUB-D-54, PUB-D-55) |
| [`../.cursor/scripts/tests/test_readme_audit_pub.py`](../.cursor/scripts/tests/test_readme_audit_pub.py) | 2027-01-02 | — | Unit tests for `readme_audit_pub.py` |
| [`../.cursor/scripts/document_chunk.py`](../.cursor/scripts/document_chunk.py) | 2026-12-24 | 1 | Markdown stats, outline, extract, and split |
| [`../scripts/skill_eval/`](../scripts/skill_eval/) | 2027-01-02 | — | Skill evaluation harness folder. The Markdown harness stays on its own row. Folder row covers the remaining files (PUB-D-52) |
| [`../scripts/tests/`](../scripts/tests/) | 2027-01-02 | — | Python unit tests and fixtures for repo check scripts (PUB-D-52) |
| [`../.github/workflows/decision-id-collision.yml`](../.github/workflows/decision-id-collision.yml) | 2026-12-24 | — | Runs the decision-ID collision check on every pull request |
| [`../.github/workflows/agent-kit-audit.yml`](../.github/workflows/agent-kit-audit.yml) | 2027-01-02 | — | Runs the INDEX register audit, the README drift prevention audit, and kit tests on every pull request |
| [`../scripts/check_activity_entry.py`](../scripts/check_activity_entry.py) | 2026-12-15 | 1 | Fails a pull request with no new activity-log entry, or one whose version 2 header is malformed (PUB-D-13, PUB-D-26). Run `python3 scripts/check_activity_entry.py <base-sha> [<head-sha>]` |
| [`../scripts/check_front_matter.py`](../scripts/check_front_matter.py) | 2026-12-15 | 1 | Fails a pull request when Markdown it adds or changes misses the version 2 header (PUB-D-22). Run `python3 scripts/check_front_matter.py --base <base-sha>` |
| [`../.github/workflows/activity-log-entry.yml`](../.github/workflows/activity-log-entry.yml) | 2026-11-25 | — | Runs the activity-entry check on every pull request |
| [`../.github/workflows/front-matter-yaml.yml`](../.github/workflows/front-matter-yaml.yml) | 2026-12-15 | — | Runs the front-matter check on every pull request (PUB-D-22) |
| [`../.cursor/rules/artifact-metadata.mdc`](../.cursor/rules/artifact-metadata.mdc) | 2026-12-15 | — | Always-on reminder that new Markdown uses the version 2 header. The standard is the rule |
| [`../.github/workflows/secret-scan.yml`](../.github/workflows/secret-scan.yml) | 2026-11-25 | — | gitleaks scan of each pull request's commits, redacted; fails on a find (PUB-D-15) |
| [`../.gitleaksignore`](../.gitleaksignore) | 2026-11-28 | — | False-positive allowlist for the secret scan: the vendored workers-best-practices example placeholder |
| [`../.github/pull_request_template.md`](../.github/pull_request_template.md) | 2026-11-25 | 1 | Pull request description: Summary, `done_when` (PUB-D-14), Checks run, Rollback, Activity log, Concerns |
| [`../.agents/skills/asd-ste100/SKILL.md`](../.agents/skills/asd-ste100/SKILL.md) | 2026-12-15 | 1 | Vendored ASD-STE100 skill, version 0.4.1, MIT, from https://github.com/danyuchn/asd-ste100-skill at `c5026c9e262e62bf8c500a46a195a92b2469765f`. Local Practical mode section. Also in this folder: `references/writing-rules.md`, `examples/before-after.md`, `examples/linter-edge-cases.md`, `scripts/ste-lint.py`, `LICENSE`, `PROVENANCE.md`. Pointers in `.claude/skills/asd-ste100/` and `.cursor/skills/asd-ste100/`. Not copied by `scripts/build-site.sh` |
| [`../.agents/skills/VENDORED.md`](../.agents/skills/VENDORED.md) | 2026-12-15 | — | Inventory of vendored skills in `.agents/skills/` (Cloudflare skills, Apache-2.0; Vercel `web-design-guidelines`, MIT; ASD-STE100, MIT) with source URLs, commits, license files and the update command. `agent_grounding: false` |
| [`../skills-lock.json`](../skills-lock.json) | 2026-11-28 | — | Lockfile the skills CLI writes for `npx skills check` and `npx skills update` |

## Cross-links

| Domain | INDEX |
|--------|-------|
| Root | [`../README.md`](../README.md) |
| Reference | [`../Reference/INDEX.md`](../Reference/INDEX.md) |
| Sisyphusdev_Site | [`../Workstreams/Sisyphusdev_Site/INDEX.md`](../Workstreams/Sisyphusdev_Site/INDEX.md) |
