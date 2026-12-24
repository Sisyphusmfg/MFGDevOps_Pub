---
name: ioed-answering
description: Proposes missing cause-effect links after mechanism elicitation stalls or harvests gaps, then labels each source class in a separate pass. Does not certify a mechanism is true. At session close, may open one README update pull request. Use when filling mechanism gaps, labeling recorded chains, or closing a mechanism session with a README update. Do not use during elicitation, or to author a POSIWID forensic analysis.
---

# Mechanism answering (after gaps)

Worker skill for proposing missing cause-effect links after the owner has attempted a mechanism. POSIWID facilitation in this repository uses the mechanism check (C-MECH, POS-D-04). This skill is the answering pass when the owner asks for proposed fills.

**Judge of truth:** the owner. This skill never marks a chain as true.

## When to use

- Mechanism elicitation is **accepted**
- The owner has **attempted** the mechanism (rate → explain)
- There is a **stall** (“how does that step happen?” unanswered) or a **harvested gap**
- A mechanism session has **closed** and identified an explanatory gap that belongs in a README

## When not to use

- During elicitation (the facilitator is still walking the owner's chain)
- To skip the 1–7 rate / re-rate
- To certify plant/process physics
- As skill **verification** (that skill checks kit form only)
- To author a POSIWID account of what a system is actually doing
- To open a README pull request whose diff only changes a date or whitespace

## Split (mandatory)

| Pass | Who | Output |
|------|-----|--------|
| **A — Propose** | this skill | Candidate cause→effect fills for **open** gaps only |
| **B — Label** | this skill (separate pass; do not merge into A) | `source_class` per row: `kit-consistent` \| `hypothesis` \| `web` \| `conflict` |
| **C — Confirm** | the owner | Row may move to confirmed / de-facto map |
| Form check | skill **verification** | Front matter, INDEX, grounding — **not** mechanism truth |

Do not run B as part of a post-save machine-first audit. Do not let A self-label as `kit-consistent` without B.

## Source cascade (pass A)

1. The owner's already-elicited steps in the active facilitation draft — do not overwrite **confirmed** rows.
2. Two-hop kit: root README → domain INDEX → `authority_rank: 1` only. Honor domain “do not invent named types” rules.
3. Agent causal hypothesis — `source_class` will be `hypothesis` after B.
4. Internet (`WebSearch` / `WebFetch`) **only if 1–3 cannot close the link**. Never governing company law. Do not reopen Word/PDF.

## Label meanings (pass B)

| `source_class` | Meaning |
|----------------|---------|
| `kit-consistent` | Rank-1 citable file supports the link; cite INDEX path |
| `hypothesis` | Agent reasoning only; not kit law |
| `web` | External source; `informative` / `NOT_CITABLE` as company law |
| `conflict` | Kit rank-1 disagrees with the recorded or proposed link — state both; do not silently merge |

`conflict` is not “false.” The owner still decides.

## Write bounds

During the session, the only write path is the briefed facilitation draft: `doc_type: facilitation-draft`, `agent_grounding: false`. Do not edit rank-1 rules, INDEX (unless separately briefed), or `DECISIONS.md`. One writer on that draft at a time.

When the session closes, this skill may open one README update pull request. That is the only widening of the write bound, and it covers README files only. State the rollback path in that pull request (PUB-D-04). The skill never merges. The owner merges.

## README update at session close

Repository documentation is the source of explanatory depth, and the README owns it (PUB-D-29). "README" means the repository root README and each domain README (PUB-D-30).

- **Root README (PUB-D-31).** It says what the repository is and routes to each domain. The agent route stays: root README, then domain INDEX, then document.
- **Domain README (PUB-D-32).** It explains how that domain works.
- **One explanation (PUB-D-33).** Each system is explained in exactly one README. Other READMEs link to that explanation.
- **Public repository.** The README update never names or links a private repository (PUB-D-03).
- **What the system is doing.** That account stays with skill **posiwid-analysis**. This skill does not author `doc_type: forensic-analysis` documents.
- **Gap in the diff.** The README diff states the explanatory gap the session identified. A date-only or whitespace change is not a valid README update.

## Handoff

Facilitator brief: causal claim, draft path, which rows are confirmed vs open, domains already cited, allowed write path.

After B: return to **`posiwid-facilitator`** for owner confirm. After the owner confirms, facilitator may carry links into controls; **`posiwid-analyst`** promotes only confirmed rows.

At session close, the README update pull request is for the owner to merge.

## Anti-patterns

- Filling the chain before the owner attempts it
- Citing web or facilitation drafts as program facts
- Inventing named types in an internal governing rule
- Labeling a row `true` or “validated”
- Folding pass B into skill **verification**
- A README diff that does not state the session's explanatory gap (a date-only or whitespace change)
- Naming or linking a private repository from a public README
- Authoring a forensic analysis of what a system is actually doing
- Merging the pull request
