---
title: POSIWID design handoff — new domains
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-24
agent_grounding: false
agent_maintenance: true
---

# POSIWID design handoff — new domains

When scaffolding a new workstream or program domain, hand off to **posiwid-analyst** (or apply skill **posiwid-analysis**) before Phase C.

**If expectations are unclear** — run **facilitation mode** first (**posiwid-facilitator**) → promotion → design save.

Full skill: [`.agents/skills/posiwid-analysis/SKILL.md`](../../posiwid-analysis/SKILL.md)

## Design executable

1. **Expectations** — purpose, constraints, stakeholders, success criteria
2. **Expected outputs** — observable deliverables or behaviours, with evidence
3. **Control methods** — measure, gate, owner, feedback cadence per output

## Artifact rules

- `doc_type: posiwid-design`
- `agent_grounding: true` only after the owner approves the design
- Co-locate in the target domain folder
- Register in the domain INDEX document register at `authority_rank: 1`
- Plan a diagnostic POSIWID run after the system goes live

## Where the source material lives

Paths below are repo-root relative. Open them through the root README or the owning domain INDEX rather than treating them as skill references.

| Material | Location |
|----------|----------|
| **Full POSIWID skill** | `.agents/skills/posiwid-analysis/SKILL.md` |
| Facilitation workflow | posiwid-analysis skill — `references/facilitation-workflow.md` |
| Design template | posiwid-analysis skill — `references/design-template.md` |
| Diagnostic template | posiwid-analysis skill — `references/analysis-template.md` |
| Facilitation session template | [`Workstreams/POSIWID_Analysis/POSIWID_Facilitation_Session_Template.md`](../../../../Workstreams/POSIWID_Analysis/POSIWID_Facilitation_Session_Template.md) |
| Canonical method | [`Persona/POSIWID_Method_Reference.md`](../../../../Persona/POSIWID_Method_Reference.md) |
| Method authority | PUB-D-05 |

## Anti-patterns

- Do not scaffold a new domain without expectations and control methods
- Do not mark a draft design `agent_grounding: true`
- Do not skip the post-go-live diagnostic comparison
