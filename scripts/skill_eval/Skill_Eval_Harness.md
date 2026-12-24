---
title: Skill evaluation harness
doc_type: procedure
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-24
agent_grounding: false
agent_maintenance: true
---

# Skill evaluation harness

Read-only checks for shared skills in `.agents/skills/`. The harness does not run a model unless `SKILL_EVAL_MODEL_CMD` is set.

## Commands

```bash
python3 scripts/skill_eval/eval_v1.py --out /tmp/skill-eval-v1
python3 scripts/skill_eval/eval_v2.py --out /tmp/skill-eval-v2
python3 scripts/skill_eval/trace_runner.py --self-test
python3 scripts/tests/test_skill_eval.py
```

Canonical skills live in `.agents/skills/`. Pointers in `.cursor/skills/` and `.claude/skills/` are not evaluated as copies.
