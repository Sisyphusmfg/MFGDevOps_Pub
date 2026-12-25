---
title: Standards Framework Template
doc_type: canonical-spec
domain: Persona
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-25
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---

# Standards Framework Template

This file is a reusable skeleton for a new standard in `MFGDevOps_Pub`. Marc Dugas approved it on 2026-12-25 as `status: Active` and `agent_grounding: true`. Agents may cite this template. Each new standard copied from the skeleton still starts as Draft until the owner approves it.

The copy-ready block emits the version 2 header (PUB-D-28). Front matter rules live in [`Artifact_Metadata_Standard.md`](Artifact_Metadata_Standard.md). POSIWID design steps live in [`POSIWID_Method_Reference.md`](POSIWID_Method_Reference.md) and [`POSIWID_Design_Goal_Agent.md`](POSIWID_Design_Goal_Agent.md).

## How to use this template

Copy the skeleton below into a new living document named `Topic_Name.md` in the domain that owns the standard. Do not edit this template in place when you write a standard.

1. Replace every `<placeholder>`. Keep the version 2 YAML keys. Quote any value that contains `: ` (colon, then a space).
2. Keep `status: Draft` and `agent_grounding: false` until the owner approves the standard. Set `agent_grounding: true` only on the owner's word.
3. Fill **Scope & System Boundary**, **Owner**, and the **Routing** line. Routing is root [`README.md`](../README.md) → that domain's `INDEX.md` → the new file.
4. Write section 1 as a POSIWID design: expectations, expected outputs, then output control. Give each output an `OUT-XX` ID.
5. Write each functional requirement so it traces to at least one `OUT-XX` and to the matching §1.3 control. Keep each requirement atomic and verifiable.
6. Register the new file in that domain's `INDEX.md`. Update the INDEX row when the file changes.
7. Record each later change in §3. Git history keeps superseded versions (PUB-D-17). Do not copy old versions into archive folders.
8. Write for a public reader (PUB-D-03). Keep internal names, people, suppliers, part numbers, and business figures out of the file.

## Copy this skeleton

```markdown
---
title: "<Standard ID> — <Standard name>"
doc_type: canonical-spec
domain: "<Domain>"
status: Draft
contributed_by: Marc Dugas
last_updated: YYYY-MM-DD
agent_grounding: false
agent_maintenance: true
authority_rank: 1
---

# <Standard ID> — <Standard name>

**Scope & System Boundary:** <what this standard covers, and what sits outside it>
**Owner:** <name>
**Routing:** root `README.md` → this domain's `INDEX.md` → this file

<One or two sentences: what the specified system is, and who uses this standard.>

## 1. Summary Expectations (POSIWID Design)

This section is the POSIWID design of the standard: what the documentation and the specified system are trying to achieve, the outputs they must produce, and the controls that keep those outputs true. The design executable is in `Persona/POSIWID_Method_Reference.md`.

### 1.1 Expectations

<What the documentation is trying to achieve.>

<What the specified system is trying to achieve.>

**Constraints**

- <constraint>
- Public-only content (PUB-D-03)

**Non-goals**

- <what this standard does not try to do>

### 1.2 Expected Outputs

| Output ID | Output | Description | Observable Evidence | Required Artifact / Format |
|-----------|--------|-------------|---------------------|----------------------------|
| OUT-01 | <name> | <what the system must produce> | <what a reviewer can observe> | <file, record, or format> |
| OUT-02 | <name> | <what the system must produce> | <what a reviewer can observe> | <file, record, or format> |

### 1.3 Output Control

| Output ID | Control Method | Pass Gate / Measure | Verification Owner | Cadence | Failure / Feedback Loop |
|-----------|----------------|---------------------|--------------------|---------|-------------------------|
| OUT-01 | <how the output is checked> | <pass condition or measure> | <who verifies> | <how often> | <what happens on failure> |
| OUT-02 | <how the output is checked> | <pass condition or measure> | <who verifies> | <how often> | <what happens on failure> |

## 2. Functional Requirements

Each requirement is atomic and verifiable. Each requirement traces to at least one `OUT-XX` in §1.2 and to the matching control in §1.3.

| Req ID | Requirement Statement | Traces To | Verification Method | Priority |
|--------|----------------------|-----------|---------------------|----------|
| REQ-01 | <shall statement> | OUT-01; §1.3 OUT-01 | <test, inspection, or review> | Must |
| REQ-02 | <shall statement> | OUT-02; §1.3 OUT-02 | <test, inspection, or review> | Must |

### 2.1 Detailed Specifications

<Optional. Put measurements, interfaces, formats, and other detail that a requirement row cannot hold. Link each detail back to a Req ID.>

## 3. Change Log

Git history keeps superseded versions (PUB-D-17). Do not copy old versions of this file.

| Date | Revision / PR | Summary of Change | Decision / Approval | Rollback Path |
|------|---------------|-------------------|---------------------|---------------|
| YYYY-MM-DD | <PR URL or revision> | <what changed and why> | <owner approval or decision ID> | Revert this PR |

## 4. Appendix

### 4.1 Definitions & Acronyms

| Term | Meaning |
|------|---------|
| POSIWID | The purpose of a system is what it does |
| <term> | <meaning> |

### 4.2 References & Linked Decisions

- `Persona/Artifact_Metadata_Standard.md` — version 2 header
- `Persona/POSIWID_Method_Reference.md` — POSIWID design executable
- <PUB-D-NN or other public decision ID, with a one-line note>
- <public source>

### 4.3 Examples, Templates, or Supporting Data

- <example, filled table, or supporting public data>
```
