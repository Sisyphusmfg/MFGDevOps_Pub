---
name: create-auditable-skill
description: "Use when authoring a new shared AI skill for this repository or rewriting an existing skill from scratch to add an explicit Intent Contract, fallbacks, progressive-disclosure references, a 7-part feedback loop, and a seed dev/held-out Test Manifest. Do NOT use for minor single-link or typo fixes, routines, or self-grading your own skill edits."
---

# Create Auditable Skill

## 1. Intent & Contract

- **Core Objective:** Author a new shared AI skill for `MFGDevOps_Pub` that is lean, unambiguous, and empirically auditable from day one—pairing an explicit Intent Contract, a verified feedback loop, and a seed dev/held-out Test Manifest.
- **Positive Triggers (Use when):**
  - Creating a new shared skill for Cursor, Claude, Gemini, or Grok Bot, or scaffolding a new `.agents/skills/<slug>/SKILL.md` pull request.
  - Rewriting an existing skill from scratch because it lacks clear pass/fail criteria, negative boundaries, fallbacks, or a feedback loop.
- **Negative Boundaries (Do NOT use when):**
  - Making a minor typo or single-link bugfix to an existing skill (use a targeted surgical pull request instead of full skill creation).
  - Authoring a one-off prompt, scheduled routine, or bot profile description (skills are generic reusable recipes, not assistant-specific routines).
  - Grading or certifying your own skill edit (independent evidence or evaluator pass only).

---

## 2. Architecture & Execution Workflow

### Deterministic rules (follow verbatim)
1. **Check canonical sources first:** Before writing a skill that cites a repo decision (`*-D-NN`), hook, or file path, open the actual file on `main` (never rely on index summaries). Preserve adopted decision wording verbatim.
2. **Enforce single-source pointers:** Never paste scripts, checklists, or long tables verbatim into `SKILL.md`. Put reusable scripts in `scripts/` and heavy rubrics/templates in `references/`, and point to them with verified relative paths.
3. **One rule, one place:** State each hard constraint once. Do not repeat the same boundary or formatting rule across multiple sections.
4. **Define observable pass/fail criteria:** Replace vague imperatives ("when warranted", "bulk or sensitive", "clearer") with testable conditions. Define both **PASS** and **FAIL** outputs and a dated execution artifact.
5. **Define explicit fallbacks:** Every external tool, secret, or user input must have a named fallback when missing, unset, or unreachable. Never leave the runtime model to guess.
6. **Verify invocation & links before PR:** Check every relative/repo link against the live `main` tree. If a skill claims to run automatically on an event (such as file save), verify `.cursor/hooks.json` or the routine trigger actually invokes it—otherwise mark invocation as manual/explicit.
7. **Complete the feedback loop:** Declare all seven loop parts (sensor, set point, comparator, effector, owner, cadence, dated execution artifact).
8. **Respect canonical repo workflow:** Shared skills go to `.agents/skills/<slug>/SKILL.md` (with matching `.cursor/skills/` and `.claude/skills/` pointer wrappers) via a pull request to `main` (including a PUB-D-08 activity entry and a PUB-D-04 rollback section). Never merge or enable auto-merge. Marc merges.

### Probabilistic latitude (adapt to domain)
- Tone, heading order inside domain steps, and prose clarity may adapt to the target host's audience as long as all five layers and deterministic gates remain intact.

### Progressive disclosure files
Load these references only when needed during authoring:
- `references/skill-template.md` — Five-layer canonical `SKILL.md` skeleton.
- `references/test-manifest-template.json` — Seed dev + held-out Test Manifest schema (Happy Path, Boundary/Edge, Negative/Contrast).
- `references/pre-pr-checklist.md` — Pre-PR audit gate.

### Explicit fallbacks & error handling
- **Missing domain context or unclear negative boundary:** Inspect sibling skills in `.agents/skills/` on `main` to infer adjacent boundaries, state the inferred negative boundaries explicitly in the draft, and flag only genuine intent ambiguities for the owner.
- **Target repo path does not exist on `main`:** Do not invent or guess a path. Mark the reference `TBD (confirm with the owner)` in the pull request description and leave dead links out of `SKILL.md`.
- **A cited decision file is missing:** Read that domain's `DECISIONS.md` on `main` plus open pull requests, and note the fallback in the pull request.

---

## 3. Tool & Schema Integration Rules (for skills that call tools)

When the skill being authored uses MCP connectors, Shell scripts, or external APIs:
1. **Order of operations:** Name strict dependencies explicitly (e.g., "Read `DECISIONS.md` on `main` before proposing a new ID").
2. **Parameter hygiene:** Mark which parameters may be inferred from context vs. which require explicit user input (and specify safe defaults for omitted optional parameters).
3. **Zero-redundancy descriptions:** Describe *when* to call a tool and *how* to interpret its output or failure—never copy-paste full tool schemas or API docs into `SKILL.md`.

---

## 4. Worked Trace Examples (Diverse Shapes)

### Example A — Standard multi-step shared skill (tool-heavy)
- **Request:** "Create a skill that checks Markdown front matter after a save."
- **Ideal trace:**
  1. Check existing `.agents/skills/` on `main` for overlap with `verification`.
  2. Draft Intent Contract with explicit negative boundary: *Do NOT use for visual design review (`design-audit`) or for rewriting English (`asd-ste100`).*
  3. Separate deterministic rules (run the front-matter check, never set `agent_grounding: true`, fallback if the script is missing) from prose summary format.
  4. Place long checklists in `references/` instead of pasting them into `SKILL.md`.
  5. Add seed Test Manifest (happy path, edge/missing-script, negative prompts split into dev and held-out).
  6. Open a pull request to `main` with `.cursor/skills/` and `.claude/skills/` wrappers, a PUB-D-08 entry, and a PUB-D-04 rollback section.

### Example B — Minimal, concise prose-only skill (no tools)
- **Request:** "Make a lightweight skill for formatting plant-floor incident updates in 3 bullets."
- **Ideal trace:**
  1. Keep `SKILL.md` under ~60 lines; skip `scripts/` and `references/` (no unnecessary files).
  2. Define hard format rules (3 bullets: What happened, Immediate containment, Next owner/date) and negative boundary (*Do NOT use for formal PFMEA or root-cause 8D reports*).
  3. Include 2 contrasting examples (one crisp 3-bullet update, one fallback asking for missing containment detail) so examples do not force one rigid wording.
  4. Attach minimal 9-prompt seed Test Manifest (3 happy, 3 edge, 3 negative).

### Example C — Edge case / graceful refusal (not a skill)
- **Request:** "Write a skill that reminds me every Monday at 8am to check Slack #ops."
- **Ideal trace:**
  1. Identify negative boundary hit: a scheduled reminder tied to a specific channel is a **routine**, not a generic reusable skill.
  2. Decline to create a skill; offer to create a scheduled routine instead.

---

## 5. Evaluation & Telemetry Layer (Required on Every New Skill)

Every new skill authored with this recipe must include a seed Test Manifest (`references/test-manifest.json` or eval bank entry) using `references/test-manifest-template.json`. The harness is `scripts/skill_eval/`.

| Test Suite Type | Purpose | Minimum Target | Split |
|---|---|---|---|
| Happy Path | Unambiguous core requests (~80% of real usage) | 3–5 prompts | Dev + Held-out |
| Boundary / Edge | Underspecified, missing-input, or tool-failure cases | 3–5 prompts | Dev + Held-out |
| Negative / Contrast | Adjacent keyword prompts that must NOT trigger this skill | 3–5 prompts | Dev + Held-out |

**Pass/Fail Gate before PR:**
- **PASS:** All 5 layers present, zero broken links on `main`, zero duplicated constraints, explicit fallbacks for every dependency, diverse examples, 7-part feedback loop declared, and seed Test Manifest meets minimum counts with held-out split isolated.
- **FAIL:** Any missing negative boundary, broken relative link, verbatim pasted script, vague untestable gate, or missing fallback blocks PR launch until fixed.
