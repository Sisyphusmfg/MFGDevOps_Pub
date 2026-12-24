---
title: Goal execution — repository routing
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-24
agent_grounding: false
agent_maintenance: true
---

# Goal execution — repository routing

Skill files stay self-contained. Route via INDEX (two hops).

## Primary sources for goal proposals (required lineage)

| Source type | What counts | How to route |
|-------------|-------------|--------------|
| **POSIWID analysis documents** | Design (`posiwid-design`), diagnostic gap tables, analyst-promoted artifacts | Domain INDEX → `POSIWID_Design_*` or named diagnostic; method: [`Persona/POSIWID_Method_Reference.md`](../../../../Persona/POSIWID_Method_Reference.md) |
| **User prompts** | The owner's explicit request in conversation | Summarize in proposal **Source lineage** (no file link required) |
| **Issue decks** | Authoritative issue / problem deck for a program | Domain INDEX → issue deck artifact when registered; else ask the owner which deck |

Supplementary only: vendor registers, session logs, web search — may support evidence, not sole basis for a new goal.

## Persona domain

| Topic | Artifact |
|-------|----------|
| Goal agent design | [`Persona/POSIWID_Design_Goal_Agent.md`](../../../../Persona/POSIWID_Design_Goal_Agent.md) |
| POSIWID method | [`Persona/POSIWID_Method_Reference.md`](../../../../Persona/POSIWID_Method_Reference.md) |

## Goal_Agent domain

| Topic | Artifact |
|-------|----------|
| Goal proposal template | [`Workstreams/Goal_Agent/Goal_Proposal_Template.md`](../../../../Workstreams/Goal_Agent/Goal_Proposal_Template.md) |
| Goal engagement template | [`Workstreams/Goal_Agent/Goal_Engagement_Template.md`](../../../../Workstreams/Goal_Agent/Goal_Engagement_Template.md) |
| Proposals | `Workstreams/Goal_Agent/Engagements/GOAL-PROP-YYYYMMDD-short-topic.md` |
| Engagements after APPROVE and CHARTER | `Workstreams/Goal_Agent/Engagements/GOAL-YYYYMMDD-short-topic.md` |
| Register | [`Workstreams/Goal_Agent/INDEX.md`](../../../../Workstreams/Goal_Agent/INDEX.md) |

## Agents

| Name | Role |
|------|------|
| goal-agent | Propose from primary sources; execute after APPROVE and CHARTER |
| posiwid-analyst | Formal POSIWID saves |
| posiwid-facilitator | Unclear expectations |
