---
title: "DMS-001 Decision Management Specification — lifecycle, row metadata, and relationship kinds"
doc_type: canonical-spec
domain: Persona
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-29
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---

# DMS-001 Decision Management Specification — lifecycle, row metadata, and relationship kinds

This file is `status: Active` and `agent_grounding: true`. Marc Dugas approved it on 2026-12-29. His words: "I want the public repo to adopt the same methods." Agents may cite this file. Decision text stays in the domain `DECISIONS.md`. `DECISIONS.md` stays `agent_grounding: false`.

**Scope & System Boundary:** This specification states how decision rows in `Sisyphusmfg/MFGDevOps_Pub` are proposed, numbered, adopted, superseded, split, and reviewed, and what metadata each new row must carry. It covers the decision table in each domain `DECISIONS.md` and the relationship metadata a new row writes. It does not edit an existing decision row or implement a parser. Decision text stays in the domain `DECISIONS.md`.

**Owner:** Marc Dugas

**Routing:** root [`README.md`](../README.md) → [`INDEX.md`](INDEX.md) → this file

## In force

Section 2.1 records the lifecycle that adopted rows already govern. Sections 1.2, 1.3, and 2.2 record the relationship metadata Marc adopted on 2026-12-29. The matching adopted rows are PUB-D-38 through PUB-D-47 in [`DECISIONS.md`](DECISIONS.md). An adopted rule is in force. A parser, a reliance flag, and a format check that consume those rules are later work. This specification does not implement them.

| Layer | State on 2026-12-29 | Where it is recorded |
|-------|---------------------|----------------------|
| Status vocabulary, five-column header, `Superseded by` | In force | PUB-D-10 |
| One decision per row; split before a partial replacement | In force | PUB-D-11 |
| Agents assign IDs; collision check fails a reused ID | In force | [`Machine_First_Guide.md`](Machine_First_Guide.md); [`../scripts/check_decision_id_collisions.py`](../scripts/check_decision_id_collisions.py); skill [`decision-review`](../.agents/skills/decision-review/SKILL.md) |
| Adoption with owner evidence; agents record what Marc said | In force | [`AGENTS.md`](AGENTS.md); skill [`decision-review`](../.agents/skills/decision-review/SKILL.md) |
| Relationship kinds on a new row | Adopted. New rows write the field. Existing rows are not relabeled by this adoption. | PUB-D-38, PUB-D-39, PUB-D-40, PUB-D-45; §1.2 OUT-02, §2.2 |
| Canonical decision ID in the Relationships field | Adopted | PUB-D-41; §2.2 |
| Advisory flag when an adopted row relies on a proposed, rejected, or superseded row | Adopted as an advisory flag. The check is not implemented in this repository. | PUB-D-42; §1.3 OUT-03 |
| Reverse list of dependents before a supersede or a rejection | Adopted. Reverse-lookup tooling is later work. | PUB-D-43; §1.3 OUT-04 |
| Later consumers store typed relationships from the Relationships field | Adopted as the consumer rule. Those consumers are later work. | PUB-D-44; §1.2 OUT-05 |
| Relationships format check | Adopted as advisory. This adoption does not introduce a failing gate. The check is not implemented in this repository. | PUB-D-46; §1.3 OUT-02 |
| This specification is Active and agent-grounding | Adopted | PUB-D-47 |

## 1. Summary Expectations (POSIWID Design)

### 1.1 Expectations

An agent can look at any decision and see which other decisions rely on it, and which ones it relies on, without interpreting the prose. The observable purpose is a decision record whose relationships are readable from a fixed field, whose lifecycle steps follow the adopted rows, and whose checks flag a broken reliance before a row is treated as settled.

Today a reader finds a mention of another decision ID in the rationale prose. Four mentions that look the same are different acts: a row that says work may proceed under a still-`proposed` ID; a row that names another ID only to say it is a different question; a row that names another ID only in an ID-availability check; and a row that names another ID only inside a shared approval quote. The worked forms are in §4.3. Those examples illustrate the field. They do not relabel the existing rows.

**Constraints:**

- Git Markdown in the domain `DECISIONS.md` stays the source of truth. Open the git file before citing a row.
- `DECISIONS.md` stays `agent_grounding: false`. This specification does not make a decision row a grounding source.
- The five columns stay Date, Decision, Rationale, Status, and Superseded by (PUB-D-10). Replacement stays in `Superseded by`.
- Current parsers in this repository recognize the five-column header. This specification does not add a column. PC-01 is settled: the Relationships field stays in the Rationale cell after `<br>`.
- New rows follow the relationship format. PUB-D-38 through PUB-D-46 are the adopted matching rows. Existing rows are not all relabeled by hand. The review set is an adopted row whose prose cites a proposed, rejected, or superseded ID.
- The method is plain Markdown and a fixed token list. Cursor, Grok Bot, Claude, and Gemini can write and read it. A host that does not load Cursor skills follows root [`../AGENTS.md`](../AGENTS.md).
- This repository is public (PUB-D-02, PUB-D-03). The specification names only this repository's files and decision IDs.
- Unknown values stay OPEN. This specification does not invent a decision ID, a status, or a relationship the row does not state.

**Non-goals:**

- Implementing a parser, a reliance flag, a format check, or reverse-lookup tooling. Those are later pull requests. The rules those tools will consume are adopted.
- Editing existing decision rows, including the example rows in §4.3.
- Relabeling every historical row.
- Changing who may adopt, reject, or merge.
- Turning the Relationships format check or the reliance flag into a failing gate.

### 1.2 Expected Outputs

| Output ID | Output | Description | Observable Evidence | Required Artifact / Format |
|-----------|--------|-------------|---------------------|----------------------------|
| OUT-01 | Lifecycle record | A reader can follow proposing, ID assignment, atomicity, adoption, superseding, splitting, and review, and can see which adopted row or skill governs each step. | Each lifecycle step in §2.1 names the adopted row or the skill. A step this specification does not change is marked in force. | §2.1; domain `DECISIONS.md` |
| OUT-02 | Relationship metadata on a new row | Each new decision row states its relationships in the fixed syntax in §2.2. A fully empty set may be written `Relationships: none.` or as the five-kind form with every kind set to `none`. Replacement stays in `Superseded by`. | The Relationships field parses without reading the rationale sentences. A row with no relationship writes `Relationships: none.` or `Relationships: relies-on=none; amends=none; split-from=none; separate-from=none; history=none.` | Relationships field on the decision row |
| OUT-03 | Reliance check | A later check flags an adopted decision that relies on a proposed, rejected, or superseded decision. The flag stays advisory. The check is not implemented in this repository. | When the check exists, its output names the adopted ID, the kind `relies-on`, and the target ID and its status. | Advisory finding, after a later implementation change |
| OUT-04 | Dependent list before replacement or rejection | When a decision is about to be superseded or rejected, the decisions that rely on it are listed for review. `amends` is on that dependent list. | The review list names each dependent ID, the kind, and the source path. An empty list is stated as empty. | Review list in the pull request that supersedes or rejects the row |
| OUT-05 | Typed relationship consumption | Later consumers store the typed relationships, and keep a plain mention distinct from a typed relationship. Those consumers are later work. | A `relies-on` edge and a `history` edge for the examples in §4.3 are different relations. Reverse lookup returns dependents of one ID. | Parsed Relationships field |

### 1.3 Output Control

| Output ID | Control Method | Pass Gate / Measure | Verification Owner | Cadence | Failure / Feedback Loop |
|-----------|----------------|---------------------|--------------------|---------|-------------------------|
| OUT-01 | Inspection of §2.1 against the named decision rows and skills | Each in-force step cites an adopted row that is still adopted, or a skill that is still the procedure | Marc Dugas | When this specification changes, and when a cited row is superseded | Correct the citation. Do not treat a superseded row as the live rule. |
| OUT-02 | Parse the Relationships field on each new row, and on an existing row that is rewritten under PUB-D-45 or that already carries a field | The field matches the grammar in §2.2. A fully empty set is `Relationships: none.` or the five-kind form with every kind set to `none`. A non-empty set uses the five-kind form, with every kind present once. A changed existing row needs the field only when it is rewritten under PUB-D-45. A status change on an old row is not flagged for a missing field. If an old row does carry a field, its grammar is still checked. | Format check, after the implementation change; Marc confirms a disputed kind | Every pull request that adds a decision row, rewrites an existing row under PUB-D-45, or changes a row that already carries a Relationships field | Return the row to the writer as an advisory finding. The format check stays advisory (PUB-D-46). This adoption does not introduce a failing gate. The format check is not implemented in this repository. |
| OUT-03 | A later check reads `relies-on` on an adopted row and reads the target status | An adopted row whose `relies-on` target is `proposed`, `rejected`, or `superseded` is flagged. A `history`, `separate-from`, `amends`, or `split-from` mention of that same target is not flagged by this gate. | Reliance check; Marc reviews the flag | Every pull request that touches a `DECISIONS.md`, after the implementation change | List the flag for Marc. Do not change the status. The flag stays advisory (PUB-D-42). The check is not implemented in this repository. |
| OUT-04 | Reverse lookup of `relies-on` and `amends` before Status becomes `superseded` or `rejected` | The pull request lists every loaded row whose Relationships field names the target with `relies-on` or `amends` | The agent writing the pull request; Marc reviews the list | Each supersede or rejection | Stop the status change until the list is in the pull request. Marc decides each dependent. |
| OUT-05 | Later consumers read the Relationships field after merge | Typed relations match the Relationships field. A prose mention that is not in that field stays a plain mention until the row is rewritten. A malformed Relationships field is reported. The decision row still loads. Reverse lookup of one ID returns the dependents. | Later consumer work; Marc reviews a mismatch | After each merge that changes a `DECISIONS.md`, once the consumers are implemented | Rebuild from git. Do not drop the decision row because the Relationships field is malformed. |

## 2. Functional Requirements

Each requirement is atomic and verifiable. Each row traces to at least one `OUT-XX` in §1.2 and to the matching §1.3 control. Requirements marked In force describe a rule that adopted rows or skills already govern. Requirements marked Adopted are the relationship metadata Marc adopted on 2026-12-29. The matching decision rows are PUB-D-38 through PUB-D-47. Tooling named in a requirement is later work unless the requirement says the tool already exists.

| Req ID | Requirement Statement | Traces To | Verification Method | Priority |
|--------|-----------------------|-----------|---------------------|----------|
| REQ-01 | The decision record shall keep each decision as one row in the owning domain `DECISIONS.md`. In force: PUB-D-10. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-02 | The Status cell shall be one of `proposed`, `adopted`, `superseded`, and `rejected`. In force: PUB-D-10. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-03 | The `Superseded by` cell shall be filled only when Status is `superseded`, and it shall name the replacement ID. In force: PUB-D-10. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-04 | Each decision row shall hold exactly one decision. In force: PUB-D-11. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-05 | When a later decision replaces part of an earlier one, the earlier row shall be split first so the replaced part has its own row. In force: PUB-D-11. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-06 | An agent shall assign the decision ID. The owner shall not be asked to number the row. In force: skill decision-review; [`Machine_First_Guide.md`](Machine_First_Guide.md). | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-07 | An agent shall check `DECISIONS.md` on `main` and open pull requests before adding, citing, or superseding a decision ID. In force: skill decision-review. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-08 | A decision ID shall not be reused or renumbered after its pull request has merged. A replacement shall use a new ID. In force: skill decision-review. | OUT-01; §1.3 OUT-01 | Test | Must |
| REQ-09 | The collision check shall fail a pull request that introduces an ID already used by a different row on the base branch, or that duplicates an ID on the head. In force: [`../scripts/check_decision_id_collisions.py`](../scripts/check_decision_id_collisions.py). | OUT-01; §1.3 OUT-01 | Test | Must |
| REQ-10 | A new row shall be written with Status `proposed`, unless the owner has adopted it or evidence supports recording `adopted`. In force: PUB-D-10; [`AGENTS.md`](AGENTS.md). | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-11 | An agent may set Status to `adopted` without escalating first only when it cites evidence that Marc stated the decision is adopted or should be adopted. In force: [`AGENTS.md`](AGENTS.md). | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-12 | An agent shall escalate a pending decision that cannot be undone, that spends money, that goes to outside people, that would set `agent_grounding` to true, or that conflicts with another stated expectation. In force: PUB-D-04; skill decision-review. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-13 | Only an explicit answer from the owner shall change a row to `adopted` or `rejected` during a decision review. Silence shall leave the row `proposed`. In force: skill decision-review. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-14 | A changed version of a decision shall be a new row with a new ID. The old row shall become `superseded`, with `Superseded by` set to the new ID. In force: PUB-D-11; skill decision-review. | OUT-01; §1.3 OUT-01 | Inspection | Must |
| REQ-15 | The decision table header shall be the five-column header. In force: PUB-D-10. | OUT-02; §1.3 OUT-02 | Inspection | Must |
| REQ-16 | Each new decision row shall carry a Relationships field in the syntax in §2.2. Adopted: PUB-D-38. | OUT-02; §1.3 OUT-02 | Test | Must |
| REQ-17 | The Relationships field shall use only these kinds: `relies-on`, `amends`, `split-from`, `separate-from`, and `history`. Adopted: PUB-D-39. | OUT-02; §1.3 OUT-02 | Test | Must |
| REQ-18 | A fully empty relationship set shall be written `Relationships: none.` or as the five-kind form with every kind set to `none`. A set that names any target shall use the five-kind form, name every kind exactly once, in the order in §2.2, and write an empty kind as `none`. Adopted: PUB-D-38. | OUT-02; §1.3 OUT-02 | Test | Must |
| REQ-19 | A replacement shall be recorded only in `Superseded by`. The Relationships field shall not carry a replacement kind. Adopted: PUB-D-40. | OUT-02; §1.3 OUT-02 | Inspection | Must |
| REQ-20 | The Relationships field shall sit in the Rationale cell, after the prose, separated from that prose by the `<br>` tag, and shall start with `Relationships:`. Adopted: PUB-D-38. PC-01 is settled on that placement. | OUT-02; §1.3 OUT-02 | Inspection | Must |
| REQ-21 | The Relationships field shall store the canonical decision ID. A former ID shall appear only in the prose and shall not be a relationship target. Adopted: PUB-D-41. | OUT-02; §1.3 OUT-02 | Inspection | Must |
| REQ-22 | A later check shall flag an adopted row whose `relies-on` target has Status `proposed`, `rejected`, or `superseded`. Adopted: PUB-D-42. The check is not implemented in this repository. | OUT-03; §1.3 OUT-03 | Test | Must |
| REQ-23 | Before a row is set to `superseded` or `rejected`, the pull request shall list every loaded row whose Relationships field names that row with `relies-on` or `amends`. Adopted: PUB-D-43. PC-02 is settled: `amends` is on the dependent list. | OUT-04; §1.3 OUT-04 | Inspection | Must |
| REQ-24 | Later consumers shall store the parsed Relationships field. A row whose field is absent shall store a null relationship set, and shall not fail the load. A malformed Relationships field shall be reported, and the decision row shall still load. Adopted: PUB-D-44. Those consumers are later work. | OUT-05; §1.3 OUT-05 | Test | Must |
| REQ-25 | Later consumers shall emit one typed relation per ID in the Relationships field, using the kind as the relation, and shall keep a plain mention for a prose ID that the field does not name. Adopted: PUB-D-44. Those consumers are later work. | OUT-05; §1.3 OUT-05 | Test | Must |
| REQ-26 | A reverse lookup shall return dependents from the typed relations, without reading rationale prose. Adopted: PUB-D-44. The lookup tooling is later work. | OUT-04; §1.3 OUT-04 | Test | Must |
| REQ-27 | A new row written after this adoption shall follow the format. Adopted: PUB-D-38. An existing row shall be rewritten only when it is in the review set and Marc reviews that case. Adopted: PUB-D-45. | OUT-02; §1.3 OUT-02 | Inspection | Must |
| REQ-28 | The relationship syntax shall be writable and readable as plain Markdown by Cursor, Grok Bot, Claude, and Gemini. Adopted: PUB-D-38. | OUT-02; §1.3 OUT-02 | Demonstration | Must |
| REQ-29 | The reliance flag in REQ-22 shall stay advisory until Marc makes that flag a failing check. Adopted: PUB-D-42. PC-03 is settled: the reliance flag stays advisory. | OUT-03; §1.3 OUT-03 | Inspection | Must |
| REQ-30 | The Relationships format check shall stay advisory until Marc makes that check a failing gate. Adopted: PUB-D-46. | OUT-02; §1.3 OUT-02 | Inspection | Must |

### 2.1 Lifecycle in force

This section describes the lifecycle as adopted rows and skills govern it today. It does not add a rule.

**Proposing.** A decision starts as a row in the domain `DECISIONS.md`. Status is `proposed` until Marc adopts or rejects it, or until evidence supports recording `adopted`. The decision-review skill walks `proposed` rows and unresolved open-question rows with Marc. The decision-briefing skill surfaces open rows, their age, and prose dependency hints such as "if `<ID>` is adopted". Those hints are read from prose today. They are not a typed relationship.

**ID assignment.** Agents assign IDs. The next free number is the highest number in that domain's `DECISIONS.md` on `main` and in open pull requests, plus one. The collision workflow fails a reused ID against the base branch. It does not see other open pull requests, so the open-pull-request check stays required. An ID is not edited after merge.

**Atomicity.** PUB-D-11: one row holds one decision. A person confirms a title that looks like two clauses joined by "and". That reading does not reject the row.

**Adoption.** An agent may set Status to `adopted` when it cites evidence that Marc stated the decision is adopted or should be adopted. The citation names who, when, where, and the quoted words when available. Only Marc adopts or rejects. An agent records what he said.

**Superseding.** A replaced row keeps its ID, Status becomes `superseded`, and `Superseded by` names the new ID (PUB-D-10).

**Splitting.** PUB-D-11: a partial replacement splits the earlier row first. The replaced part gets its own row, marked `superseded`. The rest stays. BLOG-D-08 records that it was split from BLOG-D-02. That sentence is prose today.

**Review.** Skill decision-review records only the choices Marc made. Skill decision-briefing surfaces open rows. A later reliance flag stays advisory (PUB-D-42). A later format check stays advisory (PUB-D-46). Neither check is implemented in this repository on 2026-12-29.

### 2.2 Relationship metadata

These rules are adopted. PUB-D-38 through PUB-D-46 record that adoption. New rows write the field. A parser, a reliance flag, and a format check do not yet consume the field. That tooling is later work.

**Placement.** A Markdown table cell is one line. The Relationships field therefore sits inside the Rationale cell, after the prose, and the separator that starts it is the `<br>` tag. The prose stays before that separator. The field starts immediately after the separator with `Relationships:`. The separator is the last `<br>Relationships:` in the Rationale cell, so a `<br>` earlier in the prose cannot be mistaken for it. This placement leaves the five-column header unchanged, so the current parsers still recognize the table. PUB-D-10 put replacement in `Superseded by` because a parser reads one cell. The Relationships trailer is a fixed field inside the Rationale cell, with a grammar a parser can read without interpreting the sentences before that last separator. An appended column was set aside because the current parsers accept the five-column header. A new column would hide the table until every parser changed. PC-01 is settled: the field stays in the Rationale cell after `<br>`.

**Syntax.** The field is one of these two forms. Both end with a period. No other key is allowed. The row's own ID is not a target. The row's own former ID is not a target.

Short form, allowed only when the relationship set is fully empty:

```text
Relationships: none.
```

Five-kind form, required when any target is named, and also allowed for a fully empty set:

```text
Relationships: relies-on=<ids>; amends=<ids>; split-from=<ids>; separate-from=<ids>; history=<ids>.
```

`<ids>` is `none`, or one or more targets separated by `, ` (comma and space). A target is a canonical decision ID of another decision. In the five-kind form the five kinds appear once each, in that order.

**Empty set.** A new row with no relationship writes either form:

```text
Relationships: none.
```

```text
Relationships: relies-on=none; amends=none; split-from=none; separate-from=none; history=none.
```

A missing Relationships field on a new row is a defect. A missing field on an existing row means the relationship set is unlabeled. Consumers do not invent kinds from the prose.

**Complete example row.** This is an illustration of BLOG-D-11. It does not edit the source row. The Rationale cell keeps the prose, then `<br>`, then the field:

```text
| 2026-12-15 | BLOG-D-11 — A post is ready when `status` is `Active` | A post is ready when status is Active. This row supersedes BLOG-D-08, BLOG-D-09, and BLOG-D-10.<br>Relationships: relies-on=PUB-D-21, PUB-D-25; amends=none; split-from=none; separate-from=none; history=BLOG-D-08, BLOG-D-09, BLOG-D-10. | adopted |  |
```

**Kinds, direction, and cardinality.** Direction is always from the row that carries the field to the named target. The reverse lookup is computed. It is not written on the target row.

| Kind | Meaning | Cardinality | Counts as reliance for OUT-03 and OUT-04 |
|------|---------|-------------|------------------------------------------|
| `relies-on` | This decision's force depends on the target remaining the rule it cites. If the target is `proposed`, `rejected`, or `superseded`, the reliance is broken. | 0..n | Yes |
| `amends` | This decision changes the target and leaves the target adopted. The target is not replaced. | 0..n | Yes, for the dependent list. The OUT-03 flag is limited to `relies-on`, matching the stated output control. |
| `split-from` | This row was split out of the target under PUB-D-11. | 0..1 | No |
| `separate-from` | The target is a different question. The mention distinguishes the two rows. | 0..n | No |
| `history` | The target is another decision named only as history: an ID-availability check, a shared approval quote, or another mention that does not create reliance. The stored target is the canonical ID. A former ID appears only in the prose. | 0..n | No |

One target appears under one kind on one row. If two kinds both seem true, `relies-on` wins over `amends`, and `amends` wins over `history`. `separate-from` is used only when the row's point is that the target is a different question.

**Replacement.** `Superseded by` stays the only replacement field. A superseded row may still carry a Relationships field for its other relationships. The replacement ID is not repeated as a relationship kind.

**Canonical ID.** The field stores the canonical decision ID used in this repository's decision tables. A former ID appears only in the prose. It is not a relationship target. A row's own former ID stays in the prose and is not a relationship target. An ID that is not a loaded row in this repository stays OPEN. This specification does not invent a target.

**Consumers, after a later implementation change.** The rules below are adopted. The parser, reliance flag, and format-check changes that enforce them are later work.

- A later consumer parses the Relationships field and stores the five lists. The short form `Relationships: none.` stores five empty lists. A null set means the field is absent. A malformed Relationships field is reported. The decision row still loads.
- A later consumer emits `relies-on`, `amends`, `split-from`, `separate-from`, and `history` relations from the field. It keeps a plain mention for a prose ID that the field does not name, and replacement from `Superseded by`.
- A later check reads the field. It flags REQ-22. It lists REQ-23 dependents when a pull request sets Status to `superseded` or `rejected`. It does not treat `history` or `separate-from` as reliance. The reliance flag stays advisory (PUB-D-42). The format check stays advisory (PUB-D-46).
- Reverse lookup of dependents of ID `X` is: every loaded row whose `relies-on` or `amends` list contains `X`. The lookup uses the parsed field, then the git row is opened before anyone cites it.

**Rollout.** Each new row writes the field (PUB-D-38). Existing rows stay as they are, except the review set: an adopted row whose prose cites a proposed, rejected, or superseded ID. An existing row is rewritten only for that review set after Marc reviews that case (PUB-D-45). That review decides the kind. It does not relabel the rest of the table by hand. A status change on an old row does not by itself require the field. If an old row does carry a field, its grammar is still checked.

## 3. Change Log

Git history keeps superseded versions (PUB-D-17). Do not copy old versions into `Archive/`, `archive/`, or `_vN` files.

| Date | Revision / PR | Summary of Change | Decision / Approval | Rollback Path |
|------|---------------|-------------------|---------------------|---------------|
| 2026-12-29 | Public edition | Adds the public Decision Management Specification. Records the lifecycle in force in this repository and the relationship metadata for a new row. Drops consumers and lists that this repository does not publish. | Marc Dugas, 2026-12-29: "I want the public repo to adopt the same methods." | Revert this pull request |

## 4. Appendix

### 4.1 Definitions & Acronyms

| Term | Definition |
|------|------------|
| Decision row | One row in a domain `DECISIONS.md` decision table. |
| Relationships field | The trailer of the Rationale cell, starting after the last `<br>Relationships:` with `Relationships:`. |
| Canonical ID | The decision ID stored in the Relationships field. A former ID appears only in the prose. |
| Dependent | A loaded row whose `relies-on` or `amends` list names the decision under review. |

### 4.2 References & Linked Decisions

| Reference | Role |
|-----------|------|
| [`INDEX.md`](INDEX.md) | Routing for this specification |
| [`Standards_Framework_Template.md`](Standards_Framework_Template.md) | Authoring skeleton |
| [`Artifact_Metadata_Standard.md`](Artifact_Metadata_Standard.md) | Front matter v2 |
| [`Machine_First_Guide.md`](Machine_First_Guide.md) | Where each machine-first rule lives |
| [`DECISIONS.md`](DECISIONS.md) PUB-D-10, PUB-D-11, PUB-D-17, PUB-D-38 through PUB-D-47 | HITL rationale for the lifecycle and the relationship metadata. Do not cite `DECISIONS.md` as grounding. |
| [`../.agents/skills/decision-review/SKILL.md`](../.agents/skills/decision-review/SKILL.md) | Review procedure |
| [`../.agents/skills/decision-briefing-and-routing/SKILL.md`](../.agents/skills/decision-briefing-and-routing/SKILL.md) | Briefing procedure |
| [`../scripts/check_decision_id_collisions.py`](../scripts/check_decision_id_collisions.py) | Failing ID collision check |

### 4.3 Examples

These examples show the field. They do not edit the source rows. Each field below is the trailer that follows `<br>` in the Rationale cell.

**BLOG-D-12 relies on PUB-D-19 as a constraint it answers.** The rationale says the migration rule would append `Document Type` to `title`. Illustrative field on a future rewrite of BLOG-D-12, after review:

```text
Relationships: relies-on=PUB-D-19; amends=none; split-from=none; separate-from=none; history=none.
```

**BLOG-D-11 is separate from BLOG-D-06.** Ready status and the draft-stop rule are different questions. Illustrative field:

```text
Relationships: relies-on=PUB-D-21, PUB-D-25; amends=none; split-from=none; separate-from=BLOG-D-06; history=none.
```

**BLOG-D-08 split from BLOG-D-02 and was replaced by BLOG-D-11.** Replacement stays in `Superseded by`. Illustrative field on BLOG-D-08:

```text
Relationships: relies-on=PUB-D-11; amends=none; split-from=BLOG-D-02; separate-from=none; history=BLOG-D-11.
```

**GA-D-08 split from GA-D-01.** Illustrative field on GA-D-08:

```text
Relationships: relies-on=none; amends=none; split-from=GA-D-01; separate-from=none; history=none.
```

**Empty set.** Both forms are valid:

```text
Relationships: none.
```

```text
Relationships: relies-on=none; amends=none; split-from=none; separate-from=none; history=none.
```

### 4.4 Settled choices

These choices follow the metadata standards Marc adopted for this public repository on 2026-12-29. His words: "I want the public repo to adopt the same methods."

| Choice ID | Question | Adopted answer | Other option set aside |
|-----------|----------|----------------|------------------------|
| PC-01 | Where does the Relationships field live? | Trailer of the Rationale cell, after `<br>`. The table header stays the five-column header. PUB-D-38. | Append a Relationships column after the last current column, and update every decision-table parser in the same implementation change. |
| PC-02 | Does `amends` belong on the dependent list before a supersede or a rejection? | Yes. An amendment depends on the target remaining identifiable. PUB-D-43. | Limit the dependent list to `relies-on`. |
| PC-03 | Does the reliance flag stay advisory? | Yes, until Marc makes it a failing check. PUB-D-42. | Make the reliance flag a failing check in the implementation change. |

The OUT-02 format check also stays advisory (PUB-D-46). This adoption does not introduce a failing gate.

### 4.5 Authoring snapshot, 2026-12-29

This section is a dated note from the day the public edition was written. It is not a requirement.

- This specification does not implement parsers, reliance flags, or format checks, and it does not edit existing decision rows.
- Marc Dugas approved Active status, agent grounding, and the metadata standards for this public repository on 2026-12-29.
