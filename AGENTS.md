---
title: MFGDevOps_Pub — Agent Instructions
doc_type: agent-instructions
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-24
agent_grounding: false
agent_maintenance: false
---
# Agent Operating Instructions — Root

These are behavioral instructions for agents working in `MFGDevOps_Pub`. This file is not a knowledge source.

## Where to write

| Location | Role | Agents may |
|----------|------|-----------|
| GitHub `Sisyphusmfg/MFGDevOps_Pub`, branch `main` | **Primary.** The only write path | Read and write through branches and pull requests. Marc merges |

- Commit messages are one line saying what changed and why. Reference decision IDs (e.g. `PUB-D-03`). Pull before you start (`git pull --rebase`). Never force-push `main`.
- Marc merges every pull request (PUB-D-04).
- Every pull request description follows [`.github/pull_request_template.md`](.github/pull_request_template.md). Write its `done_when` section before the work: the checkable conditions that make the pull request finished (PUB-D-14). Report each one under Checks run.
- **`main` is protected** by the GitHub ruleset "Protect main" (PUB-D-07): no deletion, no force push, changes only through a pull request, and the `check` status (public-link check) must pass. A direct push to `main` is refused. Work on a branch and open a pull request.

## Public-only rule (PUB-D-03)

This repository and sisyphusdev.com are public. The repo uses a machine-first Markdown format.

- Never add a GitHub link to a `Sisyphusmfg` repository other than `MFGDevOps_Pub`, from any file in this tree or from the website.
- Write for a public reader. Internal names, people, suppliers, part numbers and business figures stay out (PUB-D-02).
- CI enforces the link rule. [`.github/workflows/public-link-check.yml`](.github/workflows/public-link-check.yml) fails any pull request that adds a GitHub link to a `Sisyphusmfg` repository other than `MFGDevOps_Pub`. Don't weaken or bypass it.
- If you are unsure whether something is public, leave it out and ask Marc.

## Four-file domain model

| File | Answering agent may ground? |
|------|----------------------------|
| `INDEX.md` | **Yes. Canonical routing** |
| `DECISIONS.md` | **No. HITL / maintenance only** |
| `AGENTS.md` | Instructions only |
| `README.md` | **Yes, for what the repository or domain is.** Question routing stays in INDEX (PUB-D-31, PUB-D-32) |
| `*_Status.md` | Yes. Live state of a workstream |

`AGENTS.md`, `INDEX.md`, `DECISIONS.md` and `README.md` are always `status: Active` (PUB-D-23). Content maturity lives in the documents they route to. The fixed header for each filename, and the version 2 keys, are in [`Persona/Artifact_Metadata_Standard.md`](Persona/Artifact_Metadata_Standard.md). Where each rule lives is [`Persona/Machine_First_Guide.md`](Persona/Machine_First_Guide.md).

Every `DECISIONS.md` keeps its decisions in one table: `| Date | Decision | Rationale | Status | Superseded by |`. The Decision cell starts with an ID (`<PREFIX>-D-NN — title`). Status is one of `proposed`, `adopted`, `superseded`, `rejected`. `Superseded by` holds the replacing decision ID and is filled only when Status is `superseded`. Each row holds exactly one decision: when a later decision replaces part of an earlier one, split the earlier row first so the replaced part has its own row marked `superseded`. Open-work and unresolved-question tables are not decision tables (PUB-D-10, PUB-D-11).

## Routing order

1. Root [`README.md`](README.md): find the domain.
2. Domain `INDEX.md`: match the question to a document before searching file bodies.
3. Two hops at most.

## Using this repo from other agents

| Host | What it reads |
|------|----------------|
| Claude Code | Root `CLAUDE.md`, which imports root `AGENTS.md` |
| Gemini CLI | Root `GEMINI.md`, which imports root `AGENTS.md` |
| Cursor, Antigravity, others | Root `AGENTS.md` |

Skills and agents: `.agents/` is canonical (`.agents/skills/<name>/SKILL.md`, `.agents/agents/<name>.md`). `.claude/` and `.cursor/` hold short pointers to those files, never copies. Edit only `.agents/`.

| Agent or skill | Use for |
|----------------|---------|
| `goal-agent` | Running a goal: propose, charter, plan, check in, review, close |
| `goal-execution` · `goal-plan` · `goal-checkin` · `goal-review` · `goal-close` | Each step of a goal. Route: [`Workstreams/Goal_Agent/INDEX.md`](Workstreams/Goal_Agent/INDEX.md) |
| `posiwid-facilitator` | Interactive POSIWID facilitation: problems to de-facto definition, expectations and gaps |
| `posiwid-analyst` | POSIWID designs, diagnostics, promotion of drafts, simulations |
| `posiwid-analysis` · `posiwid-measurement-simulator` | POSIWID modes, and predicting the result of a change. Route: [`Workstreams/POSIWID_Analysis/INDEX.md`](Workstreams/POSIWID_Analysis/INDEX.md) |
| `machine-first-scaffold` | Scaffolding a new domain, following [`Persona/Machine_First_Method.md`](Persona/Machine_First_Method.md) (PUB-D-12). Route: [`Persona/INDEX.md`](Persona/INDEX.md) |
| `decision-review` · `decision-briefing-and-routing` | Settling a domain's open decisions with the owner, and briefing those rows in plain English |
| `research` | Research a question and write a sourced draft. Unknown values stay OPEN |
| `blog-post-creation` | Conversational blog-post drafting. A draft is not filed here (BLOG-D-06). Route: [`Workstreams/Blog/INDEX.md`](Workstreams/Blog/INDEX.md) |
| `verification` · `readme-sync` | Post-save front matter and INDEX checks, and README/INDEX register sync |
| `create-auditable-skill` | Author a new shared skill with an intent contract, fallbacks, and a seed test manifest. Harness: [`scripts/skill_eval/Skill_Eval_Harness.md`](scripts/skill_eval/Skill_Eval_Harness.md) |
| `machine-first-github-repo-authoring` · `writing-agent-docs` | Pre-PR machine-first checklist, and writing docs an agent reads |
| `document-chunking` · `pandoc` | Navigate or split large markdown; convert Word or PDF with pandoc |
| `gd-t-review` · `gd-t-strategy` · `tolerance-stack-up-allocation` | GD&T review and strategy, and 1D tolerance stack-up |
| `design-audit` · `design-md` · `interface-values` | Visual and WCAG review, DESIGN.md tokens, and interface value floors |
| `asd-ste100` · `asd-ste100-writing` | ASD-STE100 Simplified Technical English, including Practical mode (about 80% compliance) when a user asks to rephrase an answer in ASD or STE. `asd-ste100` is vendored. Inventory: [`.agents/skills/VENDORED.md`](.agents/skills/VENDORED.md) |
| `ioed-answering` | Propose missing cause-effect links after the owner attempts a mechanism. Labels are not truth |
| `transcript-ingest` | Download a meeting transcript and write a note plus Draft POSIWID files that are fine to publish |
| `interest-learning` · `workspace-chief` · `manage-a-machine-first-dropbox-workspace` | Interest profile updates, multi-bot coordination, and a Dropbox four-file workspace |
| Vendored web skills | Vendor-maintained guidance in [`.agents/skills/`](.agents/skills/): the Cloudflare skills and Vercel's `web-design-guidelines`. Sources, commits, licenses and how to update are in [`.agents/skills/VENDORED.md`](.agents/skills/VENDORED.md). |

Methods agents follow live in Persona (PUB-D-05): [`Persona/Machine_First_Method.md`](Persona/Machine_First_Method.md), [`Persona/POSIWID_Method_Reference.md`](Persona/POSIWID_Method_Reference.md), [`Persona/POSIWID_Diagnostic_Grounding.md`](Persona/POSIWID_Diagnostic_Grounding.md) and [`Persona/POSIWID_Design_Goal_Agent.md`](Persona/POSIWID_Design_Goal_Agent.md). If a skill and its Persona method disagree, the Persona method wins.

## Agent activity log

Each entry is its own file in `Persona/Agent_Activity_Log/`, named `YYYY-MM-DD_HHMM_<agent>_<topic>.md` in America/New_York time (PUB-D-08). Before you start, read the newest 20 entries: the last 20 files by name in that folder (if it has fewer than 20, read the tail of [`Persona/Agent_Activity_Log.md`](Persona/Agent_Activity_Log.md), which keeps older entries and the entry format, PUB-D-09). After acting, add one entry file in the same pull request as the change it describes; CI (`.github/workflows/activity-log-entry.yml`) fails a pull request without one or with a malformed one (PUB-D-13). Do not edit an entry after it merges; a correction is a new entry file. Do not register entry files in an INDEX. The log is `agent_grounding: false`.

## Problem-solving format (POSIWID)

Describe systems as:

1. What is the system doing?
2. What is it expected to do?
3. What are the gaps?
4. What changes would close the gaps?
5. What is the measurable change? State it with a baseline, a current value and a target, and say how to check it.

Design artifacts use `doc_type: posiwid-design`. Diagnostics use `doc_type: forensic-analysis`.

## Reversibility (PUB-D-04)

1. Every pull request states its rollback path before merge: how to undo the change and what the undo restores. For most pull requests the path is `revert this PR`.
2. Prefer reversible designs: additive changes, and parallel paths over in-place replacement.
3. Some changes can't be undone: data deletion, a history rewrite, a publication, or a rename that breaks external links. Flag each one `IRREVERSIBLE` in the pull request description, with the reason and the risk. Marc must approve it explicitly. Agents never merge it.
4. After merge, observe what the change actually does, and roll back if it diverges from intent. A deploy to sisyphusdev.com is a publication: record it in the site's status file.

## Domains

| Domain | INDEX |
|--------|-------|
| Persona | [`Persona/INDEX.md`](Persona/INDEX.md) |
| Reference | [`Reference/INDEX.md`](Reference/INDEX.md) |
| Sisyphusdev_Site | [`Workstreams/Sisyphusdev_Site/INDEX.md`](Workstreams/Sisyphusdev_Site/INDEX.md) |
| POSIWID_Analysis | [`Workstreams/POSIWID_Analysis/INDEX.md`](Workstreams/POSIWID_Analysis/INDEX.md) |
| Goal_Agent | [`Workstreams/Goal_Agent/INDEX.md`](Workstreams/Goal_Agent/INDEX.md) |
| Blog | [`Workstreams/Blog/INDEX.md`](Workstreams/Blog/INDEX.md) |
| Product_Lifecycle | [`Workstreams/Product_Lifecycle/INDEX.md`](Workstreams/Product_Lifecycle/INDEX.md) |

## Hard rules

- Never write passwords, passphrases, API keys or tokens, SSNs, government ID numbers, or bank, card or account numbers into any file. CI scans each pull request's commits for secrets and fails it on a find (`.github/workflows/secret-scan.yml`, PUB-D-15).
- **Work that spans sessions keeps a progress file (PUB-D-16).** Before starting, list `Persona/Progress/PROGRESS_*.md` and read any `status: Active` file that matches the task. When work will not finish in one session or one pull request, create `Persona/Progress/PROGRESS_<Topic>.md` from [`Persona/Progress_Template.md`](Persona/Progress_Template.md) and update it in every pull request of that work. Set `status: Closed` with an Outcome when it ends.
- **No archive folders (PUB-D-17, Marc 2026-11-25).** Edit files in place in git. Old versions live in git history (`git log -p <file>`, or the file's history on GitHub); a document's standing comes from its front matter (`status`, `agent_grounding`) and its INDEX row (`authority_rank`). Don't create `Archive/`, `archive/` or `_vN` copies. To retire a file, delete it in a pull request (git keeps it) or mark it `status: Superseded` and drop its INDEX route.
- **Front matter is version 2 (PUB-D-18 through PUB-D-28).** Snake_case keys, the seven `status` values, and the fixed routing-file headers are in [`Persona/Artifact_Metadata_Standard.md`](Persona/Artifact_Metadata_Standard.md). Change `last_updated` only when the file's content changes (PUB-D-27). `scripts/check_front_matter.py` fails a pull request when Markdown it adds or changes breaks that header (PUB-D-22). A template that shows how to write a file emits that header (PUB-D-28).
- **Each system is explained in exactly one README (PUB-D-33).** The root README says what the repository is and routes to domains (PUB-D-31). Each domain README explains that domain (PUB-D-32).
- When a file changes, update its row in the domain `INDEX.md` register (date, description).
- Every `.md` artifact needs front matter per [`Persona/Artifact_Metadata_Standard.md`](Persona/Artifact_Metadata_Standard.md). Non-markdown files get a register row in their domain INDEX.
- Each operated workstream keeps a `*_Status.md`. Update it at the end of every session, and record system state from live output, not from memory.
- `Inbox/` is a drop zone. File each item into a domain and register it in that domain's INDEX.
- Cite an artifact only when an INDEX row routes to it at `authority_rank: 1`. Do not cite `DECISIONS.md`.
- Run scripts as `bash script.sh`.

Live write paths: `Persona/`, `Reference/`, `Workstreams/Sisyphusdev_Site/`, `Workstreams/POSIWID_Analysis/`, `Workstreams/Goal_Agent/`, `Workstreams/Blog/`, `Workstreams/Product_Lifecycle/`, `.agents/`, `.claude/`, `.cursor/`, `scripts/`, root `wrangler.jsonc`, `.github/`, root `README.md`, root `AGENTS.md`.

**Merging to `main` deploys sisyphusdev.com** (Cloudflare Workers Builds, SDEV-D-05). A pull request that changes what the site serves says so in its description.
