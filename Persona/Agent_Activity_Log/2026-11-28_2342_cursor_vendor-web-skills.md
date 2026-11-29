---
Document Type: Agent Activity Entry
doc_type: record
Status: Active
agent_grounding: false
Agent: Cursor cloud agent
Timestamp: "2026-11-28T23:42:00-05:00"
Pull Request: this pull request
Decisions: none
---

# 2026-11-28T23:42:00-05:00 — Cursor cloud agent

Vendored the public Cloudflare skills (Apache-2.0) and Vercel's `web-design-guidelines` skill (MIT) into `.agents/skills/`, with the upstream license texts, `VENDORED.md`, and `skills-lock.json`. Added one line in root `AGENTS.md` and register rows in `Persona/INDEX.md`. Allowed one gitleaks false positive: a placeholder key in the vendored workers-best-practices example. The site build does not copy this folder. Rollback: revert this pull request.
