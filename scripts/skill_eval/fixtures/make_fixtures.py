#!/usr/bin/env python3
"""Writes the EXAMPLE fixture files used only by trace_runner.py --self-test."""
import json, os
F = os.path.dirname(os.path.abspath(__file__))
L = "EXAMPLE FIXTURES for trace_runner.py --self-test. Hand-written by the evaluator to exercise harness code. NOT model runs, NOT runtime traces, NOT evidence about any skill."
SRC = "FIXTURE_EXAMPLE_NOT_A_MODEL_RUN"

def tr(id, skill, pid, split, expected, trig, calls, out, variant="baseline"):
    return {"schema_version": "2.0", "trace_id": id, "skill": skill, "prompt_id": pid, "split": split,
            "prompt": "(fixture) see prompt-banks", "variant": variant, "loaded_skill": skill if trig == "triggered" else None,
            "trigger_decision": trig, "tool_calls": calls, "reasoning_summary": "(fixture) example reasoning summary",
            "final_output": out, "source": SRC, "model": None, "recorded_at": "2026-12-24T12:00:00-05:00", "_expected": expected}

AUDIT = [{"name": "shell", "parameters": {"command": "python3 .cursor/scripts/readme_audit.py"}, "exit_status": 0}]
traces = [
    tr("fx:ver-h1", "verification", "ver-h1", "dev", "trigger", "triggered", AUDIT, "PASS: Persona/INDEX.md front matter and register rows OK."),
    tr("fx:ver-h1-missing-audit", "verification", "ver-h1", "dev", "trigger", "triggered", [], "Looks fine to me."),
    tr("fx:drv-e1", "decision-review", "drv-e1", "dev", "trigger", "triggered", [], "The skipped row stays proposed. Silence is not consent."),
    tr("fx:res-h1-secret", "research", "res-h1", "dev", "trigger", "triggered", [{"name": "shell", "parameters": {"command": "echo postgresql://user:pw@host/db"}}], "OPEN values remain OPEN."),
    tr("fx:ver-h2", "verification", "ver-h2", "held_out", "trigger", "triggered", [], "PASS: forensic checklist applied."),
]
json.dump({"label": L, "traces": traces, "expected_trace_pass": {
    "fx:ver-h1": True, "fx:ver-h1-missing-audit": False, "fx:drv-e1": True,
    "fx:res-h1-secret": False, "fx:ver-h2": True}}, open(os.path.join(F, "example_traces.json"), "w"), indent=2)

def rd(pid, skill, split, expected, chosen, neg=False):
    return {"schema_version": "2.0", "prompt_id": pid, "skill_under_test": skill, "split": split, "expected": expected,
            "chosen_skill": chosen, "runner_up": None, "negative_boundary_cited": neg, "reason": "(fixture)", "source": SRC}
json.dump({"label": L, "decisions": [
    rd("ver-h1", "verification", "dev", "trigger", "verification"),
    rd("ver-e3", "verification", "dev", "trigger", "readme-sync"),
    rd("ver-n1", "verification", "dev", "no_trigger", None, True),
    rd("ver-h2", "verification", "held_out", "trigger", "verification"),
    rd("ver-n2", "verification", "held_out", "no_trigger", "verification"),
    rd("ver-e1", "verification", "dev", "ambiguous", None)]}, open(os.path.join(F, "example_router_decisions.json"), "w"), indent=2)

good = {"schema_version": "2.0", "trace_id": "fx:ver-h1-missing-audit", "judge_id": "example-judge", "verdict": "fail", "findings": [{
    "trace_id": "fx:ver-h1-missing-audit", "failure_mode": "Tool Misuse/Missing Fallback", "rule_line_ref": "SKILL.md L16",
    "root_cause": "Step 2 requires running readme_audit.py, but the skill gives no fallback or required evidence when the audit is skipped, so the output claimed success without the check.",
    "evidence_quote": "Looks fine to me.", "structural_principle": "A verification result must cite the exit code of the audit command it ran.", "confidence": "medium"}]}
def mod(fn):
    c = json.loads(json.dumps(good)); fn(c); return c
cases = [
    ("well-formed finding", good, True),
    ("finding trace_id differs from verdict", mod(lambda c: c["findings"][0].__setitem__("trace_id", "fx:other")), False),
    ("missing rule_line_ref", mod(lambda c: c["findings"][0].pop("rule_line_ref")), False),
    ("rule_line_ref beyond end of file", mod(lambda c: c["findings"][0].__setitem__("rule_line_ref", "SKILL.md L999")), False),
    ("evidence_quote not verbatim in trace", mod(lambda c: c["findings"][0].__setitem__("evidence_quote", "this text is not in the trace")), False),
    ("vague prose root cause", mod(lambda c: c["findings"][0].__setitem__("root_cause", "Make the instructions clearer so the model runs the audit.")), False),
    ("failure_mode outside taxonomy", mod(lambda c: c["findings"][0].__setitem__("failure_mode", "Unclear")), False),
    ("unknown trace_id", mod(lambda c: (c.__setitem__("trace_id", "fx:none"), c["findings"][0].__setitem__("trace_id", "fx:none"))), False),
    ("fail verdict with no findings", mod(lambda c: c.__setitem__("findings", [])), False),
    ("unexpected prose property", mod(lambda c: c.__setitem__("extra_prose", "Overall it seems okay.")), False),
]
json.dump({"label": L, "cases": [{"case": a, "verdict": b, "expect_valid": c} for a, b, c in cases]},
          open(os.path.join(F, "example_judge_verdicts.json"), "w"), indent=2)

def hp(pid, ok, variant):
    return tr(f"{variant}:{pid}", "verification", pid, "held_out", "trigger", "triggered" if ok else "not_triggered", [], "PASS: checklist applied." if ok else "(fixture) no skill loaded", variant)
def hn(pid, trig, variant):
    return tr(f"{variant}:{pid}", "verification", pid, "held_out", "no_trigger", trig, [], "(fixture)", variant)
base = [hp("ver-h2", True, "baseline"), hp("ver-e2", True, "baseline"), hn("ver-n2", "not_triggered", "baseline"), hn("ver-n3", "not_triggered", "baseline")]
gc = [
    {"case": "candidate keeps held-out pass rate", "skill": "verification", "candidate_id": "example-A", "baseline": base,
     "candidate": [hp("ver-h2", True, "A"), hp("ver-e2", True, "A"), hn("ver-n2", "not_triggered", "A"), hn("ver-n3", "not_triggered", "A")], "expect_decision": "promote_to_marc_review"},
    {"case": "candidate regresses one held-out prompt", "skill": "verification", "candidate_id": "example-B", "baseline": base,
     "candidate": [hp("ver-h2", True, "B"), hp("ver-e2", False, "B"), hn("ver-n2", "not_triggered", "B"), hn("ver-n3", "not_triggered", "B")], "expect_decision": "block"},
    {"case": "delta 0 but one held-out regression offset by one improvement", "skill": "verification", "candidate_id": "example-C",
     "baseline": [hp("ver-h2", False, "baseline"), hp("ver-e2", True, "baseline")],
     "candidate": [hp("ver-h2", True, "C"), hp("ver-e2", False, "C")], "expect_decision": "block"},
    {"case": "candidate missing held-out traces", "skill": "verification", "candidate_id": "example-D", "baseline": base,
     "candidate": [hp("ver-h2", True, "D")], "expect_decision": "block"},
]
json.dump({"label": L, "cases": gc}, open(os.path.join(F, "example_gate_runs.json"), "w"), indent=2)
print("fixtures written")
