---
name: "Decision Briefing and Routing"
description: "Use when showing open/proposed decisions, explaining a decision's context and simulated impact (adopt, reject, defer), or routing the owner's decision response. Do not use to settle a row yourself (use decision-review) or to write a sourced research draft (use research)."
---
# Decision Briefing and Routing

Use this skill to surface open (`proposed`) decisions clearly, explain their context and simulated impact in plain English, and record or route the owner's call.

## 1. Gather open decisions (read-only)
1. **Read git, not a cache.** Pull `main`. Open each domain `DECISIONS.md` through root `README.md` → domain `INDEX.md`.
2. **Collect open (`proposed`) rows** from the decision table (`Date | Decision | Rationale | Status | Superseded by`). Open-question tables are not decision rows.
3. **Check open pull requests** that touch `DECISIONS.md`. Note rows being adopted or newly proposed in flight so counts and IDs stay accurate.

If a `DECISIONS.md` file cannot be read, say so and continue with the files that opened. Do not invent rows.

## 2. Group, age, and map dependencies
- Group open rows by **folder/domain**.
- Compute **age** from the row date.
- Detect **dependency chains** (e.g., child rows whose text says "if `<ID>` is adopted") and flag the parent row first so the owner does not review gated children out of order.
- Flag **irreversible, spend, or external-facing** decisions separately from routine reversible ones.

## 3. Present the overview dashboard
- Never dump a huge flat list into chat. Start with a concise dashboard grouped by domain:
  - Domain / folder, open count, oldest age, key theme or parent blocker.
  - Note any open pull requests that would add or close rows once merged.
- Recommend a **focused first batch** (3–5 decisions, starting with high-leverage parent rows or oldest blockers) and ask which batch or domain the owner wants to walk through.
- If there are more than 10 open decisions and the owner wants to browse all of them at once, offer a Page (Canvas) dashboard.

## 4. Brief each decision in plain English
When walking through a decision (or a tight parent + gated children cluster), ground yourself by reading the linked `DECISIONS.md` section and the source document the rationale names, then present:
- **Decision ID & plain-English question:** One clear sentence stating what is actually being decided, with a link to the `DECISIONS.md` file.
- **Context:** Two to three plain sentences explaining why it came up, what system/goal it affects, and any related adopted decisions it builds on.
- **What happens if you ADOPT:** Concrete next step, what changes in the repo or live system, and the rollback path (or an explicit `IRREVERSIBLE` flag).
- **What happens if you REJECT:** What stays unchanged and what proposed work is dropped or needs a new approach.
- **What happens if you DEFER:** What stays blocked and what continues unaffected.
- **Atomicity check:** If a row bundles separable choices that could be partly adopted, flag it so the owner can split it into atomic decisions.
- **Recommendation (optional):** When one choice clearly follows from the owner's stated expectations, name it in one line, while keeping the call strictly the owner's.

## 5. Capture the decision and route it
Once the owner states their call (Adopt, Reject, Defer, or Split + edits):
1. **Confirm exact scope** if anything is ambiguous (e.g., whether child rows follow a parent decision).
2. **Record only the owner's words.** Use skill **decision-review** to write the row. Do not flip status without the owner's explicit words for that specific decision.
3. **Tell the owner** in one short line what was recorded and what happens next.

## Hard rules
- Never mark a decision `adopted` or flip `agent_grounding: true` without the owner's explicit words for that specific decision.
- Never ask the owner to number decision IDs. Take the next free number from that domain's `DECISIONS.md` on `main` and from open pull requests that touch it.
- Never fabricate context, rationale, or impact that is not backed by a file you opened.
- `DECISIONS.md` is HITL maintenance, not grounding.
