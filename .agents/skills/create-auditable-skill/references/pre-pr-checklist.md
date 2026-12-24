# Pre-PR Auditable Skill Checklist

Run before launching a pull request for any new or rewritten shared skill:

1. **Intent & Negative Boundaries:**
   - [ ] Frontmatter `description` states both *when to use* and *when NOT to use*.
   - [ ] Checked sibling skills in `.agents/skills/` on `main` for trigger overlap.
2. **No Drift or Bloat:**
   - [ ] No scripts or long reference tables pasted verbatim into `SKILL.md` (pointers only).
   - [ ] Each hard constraint is stated once (no 3x–4x copy-paste across sections).
   - [ ] Zero vague imperatives ("when warranted", "bulk or sensitive") without testable thresholds.
3. **Fallbacks & Grounding:**
   - [ ] Every external tool, secret, or optional input has an explicit fallback.
   - [ ] Any cited `*-D-NN` decision was opened in git on `main` and adopted wording preserved verbatim.
   - [ ] Every relative/repo link verified against the live `main` file tree (zero 404s or non-existent folders).
4. **Examples & Telemetry:**
   - [ ] 2–4 diverse examples covering different output shapes and at least one fallback/edge trace.
   - [ ] Seed Test Manifest included (3–5 Happy Path, 3–5 Boundary/Edge, 3–5 Negative/Contrast, split into dev + held-out).
5. **Loop & Repo Guardrails:**
   - [ ] Both PASS and FAIL outputs defined; if automatic invocation is claimed, `.cursor/hooks.json` or routine trigger verified.
   - [ ] 7-part feedback loop declared.
   - [ ] Matching `.cursor/skills/<slug>/SKILL.md` and `.claude/skills/<slug>/SKILL.md` pointer wrappers planned. Canonical copy stays in `.agents/skills/`.
   - [ ] PUB-D-08 activity entry and PUB-D-04 rollback/IRREVERSIBLE section included in the pull request.
