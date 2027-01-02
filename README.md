---
title: MFGDevOps_Pub — Overview
doc_type: readme-index
status: Active
contributed_by: Marc Dugas
last_updated: 2027-01-02
agent_grounding: true
agent_maintenance: true
---

# MFGDevOps_Pub — Public Manufacturing DevOps Router

The public, machine-first workspace for Sisyphus Manufacturing: tools, methods and sites for manufacturing, shared openly. It uses the four-file model (INDEX · DECISIONS · AGENTS · README).

- **Primary (write here):** GitHub [`Sisyphusmfg/MFGDevOps_Pub`](https://github.com/Sisyphusmfg/MFGDevOps_Pub), branch `main` (PUB-D-01).
- **Public by design:** everything in this tree can be read by anyone. GitHub links here point only at this repository (PUB-D-03).
- **Live site:** [sisyphusdev.com](https://sisyphusdev.com) is built from the repo by Cloudflare Workers Builds on every push to `main`. Routing and deploy: [`Workstreams/Sisyphusdev_Site/`](Workstreams/Sisyphusdev_Site/INDEX.md).

**Agents:** read [`AGENTS.md`](AGENTS.md) first, then route **root README → domain INDEX → document** (two hops max). Before you act, read the newest entries: the last files in `Persona/Agent_Activity_Log/` (format and older entries in [`Persona/Agent_Activity_Log.md`](Persona/Agent_Activity_Log.md), reached through [`Persona/INDEX.md`](Persona/INDEX.md)). Add one entry file in the same pull request as your change. Every pull request states its rollback path before merge (PUB-D-04).

## Subfolder index

| Domain | Purpose | INDEX |
|--------|---------|-------|
| `Persona/` | The methods agents follow (POSIWID, goal agent), the machine-first guide, the metadata standard, repo-wide decisions, shared agent activity log | [`Persona/INDEX.md`](Persona/INDEX.md) |
| `Reference/` | Public method references. Empty until the first reference is published | [`Reference/INDEX.md`](Reference/INDEX.md) |
| `Workstreams/Sisyphusdev_Site/` | sisyphusdev.com: home page and app directory, deploy procedure, live status. Owns root `wrangler.jsonc` and `scripts/build-site.sh` | [`Workstreams/Sisyphusdev_Site/INDEX.md`](Workstreams/Sisyphusdev_Site/INDEX.md) |
| `Workstreams/POSIWID_Analysis/` | POSIWID work: agent layer routing, facilitation template, analysis register, and the POSIWID and POSIWID Design forms at purpose.sisyphusdev.com | [`Workstreams/POSIWID_Analysis/INDEX.md`](Workstreams/POSIWID_Analysis/INDEX.md) |
| `Workstreams/Goal_Agent/` | How AI manages goals: method, goal-agent and skills, templates, engagement register, and the goal form at purpose.sisyphusdev.com/goals | [`Workstreams/Goal_Agent/INDEX.md`](Workstreams/Goal_Agent/INDEX.md) |
| `Workstreams/Blog/` | The blog at blog.sisyphusdev.com: one Markdown file per post, the post template and the post register | [`Workstreams/Blog/INDEX.md`](Workstreams/Blog/INDEX.md) |
| `Workstreams/Product_Lifecycle/` | Product design lifecycle from requirements to end of life, and the manufacturing system for one fastened joint, including where the work order, product model, and serial sit on the unit | [`Workstreams/Product_Lifecycle/INDEX.md`](Workstreams/Product_Lifecycle/INDEX.md) |
| `.agents/` (`.claude/`, `.cursor/` point to it) | AI agent layer: goal and POSIWID agents and skills, plus shared skills for research, verification, GD&T, design review, and skill authoring. Vendored skills, including asd-ste100, are registered in [`Persona/INDEX.md`](Persona/INDEX.md) | [`Persona/INDEX.md`](Persona/INDEX.md) |
| `wrangler.jsonc` · `scripts/` | Cloudflare Worker config and the build that assembles the site. Merging to `main` deploys (SDEV-D-05) | [`Workstreams/Sisyphusdev_Site/INDEX.md`](Workstreams/Sisyphusdev_Site/INDEX.md) |
| `.github/workflows/` | CI: public-link check (PUB-D-03), activity-log entry (PUB-D-13), secret scan (PUB-D-15), front matter (PUB-D-22), decision-ID collision, agent-kit audit | [`public-link-check.yml`](.github/workflows/public-link-check.yml) |
| `Inbox/` | Unsorted drops waiting to be filed (not grounding) | [`Inbox/README.md`](Inbox/README.md) |

## Rules of the road

- Every domain folder has INDEX / DECISIONS / AGENTS / README. Operated workstreams also keep a `*_Status.md`.
- New domain: copy an existing domain's four files, then add a row here and add the folder to `LIVE_SCOPES` in [`.cursor/scripts/readme_audit_pub.py`](.cursor/scripts/readme_audit_pub.py). The domain `INDEX.md` holds the file register. This README does not copy that register and does not hard-code a decision ceiling.
- Projects published here are written for a public reader (PUB-D-02). Each one becomes its own domain under `Workstreams/`. When it has a usable app, it also gets a card on sisyphusdev.com.
- Secrets (passwords, passphrases, tokens, keys, account or ID numbers) are **never** stored in this tree.
- License: [`LICENSE`](LICENSE).
