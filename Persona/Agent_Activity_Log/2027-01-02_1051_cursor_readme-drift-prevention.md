---
title: "Add README drift prevention audit"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2027-01-02
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2027-01-02T10:51:38-0500"
Pull Request: https://github.com/Sisyphusmfg/MFGDevOps_Pub/pull/50
Decisions: PUB-D-03, PUB-D-04, PUB-D-08, PUB-D-13, PUB-D-31, PUB-D-34, PUB-D-48, PUB-D-49, PUB-D-50, PUB-D-51, PUB-D-52, PUB-D-53, PUB-D-54, PUB-D-55, PUB-D-56
---

# 2027-01-02T10:51:38-0500 — Cursor cloud agent

Marc Dugas, 2027-01-02 10:43 AM ET: "Implement the updated standard in the rest of my active GitHub repositories." Added `.cursor/scripts/readme_audit_pub.py` with `LIVE_SCOPES` as the canonical live-domain list, a `--live-only` register audit, stale README decision-ceiling detection, and `--base` INDEX date freshness. Added unit tests in `.cursor/scripts/tests/test_readme_audit_pub.py`. Updated `.github/workflows/agent-kit-audit.yml` to fetch full history, run the new audit on pull requests, and run the unit tests. Pointed root `AGENTS.md` § Domains at `LIVE_SCOPES`. Audited the root README and live domain READMEs: none hard-code a decision ceiling or duplicate an INDEX register. Recorded adopted rows PUB-D-48 through PUB-D-56. Updated `Persona/Machine_First_Guide.md` (`status: Active`, `agent_grounding: true`, `last_updated: 2027-01-02`) with § README drift prevention. Registered the new script, tests, `scripts/skill_eval/`, and `scripts/tests/` in `Persona/INDEX.md`, and registered the remaining `scripts/test/` files in the Sisyphusdev_Site INDEX. Highest PUB-D on `main` was PUB-D-47; no open pull requests held a later ID. This change does not alter what sisyphusdev.com serves.

## Rollback

Revert this pull request. That restores the previous AGENTS domain table, INDEX rows, workflow, and guide text, and removes the new audit script and tests.

Blast radius: pull-request CI for this repository, plus the Persona guide, decisions, and INDEX. Live site pages are unchanged.

IRREVERSIBLE: none
