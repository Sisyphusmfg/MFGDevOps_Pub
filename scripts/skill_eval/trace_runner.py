#!/usr/bin/env python3
"""skill-evidence-eval v2 trace harness: Stages 2A, 2B, 3, 4.

  Stage 2A  Real router trigger harness: every dev + held-out prompt is routed against all
            canonical skill descriptions; explicit negative-boundary assertion.
  Stage 2B  Full execution trace capture: prompt, loaded skill, trigger decision, tool calls
            and parameters, reasoning summary, final output, deterministic assertions.
  Stage 3   Independent judge contract: rubric prompt + strict JSON verdict validation.
  Stage 4   Held-out anti-Goodhart gate: blocks a candidate diff if held_out_delta < 0 or any
            held-out prompt that passed on baseline fails on the candidate.

Model access (the single plug-in hook):
  SKILL_EVAL_MODEL_CMD  a shell command that reads one JSON request on stdin and writes one
                        JSON response on stdout. Any provider works behind a small adapter
                        (see model_adapter_example.py). Optional: SKILL_EVAL_MODEL_NAME (label).
  Without it, --live refuses to run and writes nothing that looks like a model result.

Usage:
  python3 trace_runner.py --inventory
  python3 trace_runner.py --self-test
  python3 trace_runner.py --live [--skills a,b,c]
  python3 trace_runner.py --validate-judge FILE
  python3 trace_runner.py --gate BASELINE_TRACES CANDIDATE_TRACES --skill SLUG --candidate-id ID
"""
import argparse, datetime, json, os, re, shlex, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = ["verification", "decision-review", "research"]
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DEFAULT_SKILLS_DIR = os.path.join(REPO_ROOT, ".agents", "skills")
SCHEMA_VERSION = "2.0"
FIXTURE = "FIXTURE_EXAMPLE_NOT_A_MODEL_RUN"

def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")

def load(p):
    return json.load(open(p, encoding="utf-8"))

def dump(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, "w", encoding="utf-8"), indent=2)

# ------------------------------------------------------------ tiny JSON-schema validator (subset)
def validate(inst, schema, path="$"):
    errs = []
    t = schema.get("type")
    types = t if isinstance(t, list) else ([t] if t else [])
    def is_type(x, ty):
        return {"object": isinstance(x, dict), "array": isinstance(x, list), "string": isinstance(x, str),
                "boolean": isinstance(x, bool), "null": x is None,
                "integer": isinstance(x, int) and not isinstance(x, bool),
                "number": isinstance(x, (int, float)) and not isinstance(x, bool)}.get(ty, True)
    if types and not any(is_type(inst, ty) for ty in types):
        return [f"{path}: expected {types}, got {type(inst).__name__}"]
    if "const" in schema and inst != schema["const"]:
        errs.append(f"{path}: must equal {schema['const']!r}")
    if "enum" in schema and inst not in schema["enum"]:
        errs.append(f"{path}: {inst!r} not in {schema['enum']}")
    if isinstance(inst, str):
        if "minLength" in schema and len(inst.strip()) < schema["minLength"]:
            errs.append(f"{path}: shorter than {schema['minLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], inst):
            errs.append(f"{path}: does not match {schema['pattern']}")
    if isinstance(inst, dict):
        for k in schema.get("required", []):
            if k not in inst:
                errs.append(f"{path}: missing required '{k}'")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for k in inst:
                if k not in props:
                    errs.append(f"{path}: unexpected property '{k}'")
        for k, v in inst.items():
            if k in props:
                errs += validate(v, props[k], f"{path}.{k}")
    if isinstance(inst, list) and "items" in schema:
        for i, v in enumerate(inst):
            errs += validate(v, schema["items"], f"{path}[{i}]")
    return errs

def schema(name):
    return load(os.path.join(HERE, "schemas", name))

# ------------------------------------------------------------ model hook
MODEL_ENV_NAMES = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "XAI_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY",
                   "OPENROUTER_API_KEY", "GROQ_API_KEY", "MISTRAL_API_KEY", "TOGETHER_API_KEY", "HF_TOKEN",
                   "AZURE_OPENAI_API_KEY", "SKILL_EVAL_MODEL_CMD"]
MODEL_CLIS = ["openai", "anthropic", "claude", "codex", "gemini", "llm", "ollama", "llama-cli", "llama-server",
              "litellm", "grok", "cursor-agent", "aider", "vllm"]

def inventory():
    return {"checked_at": now(),
            "model_cli_on_path": {c: bool(shutil.which(c)) for c in MODEL_CLIS},
            "model_env_var_present": {n: (n in os.environ and bool(os.environ.get(n, "").strip())) for n in MODEL_ENV_NAMES},
            "note": "Presence only; no value was read or printed."}

def model_available():
    return bool(os.environ.get("SKILL_EVAL_MODEL_CMD", "").strip())

def call_model(request):
    cmd = os.environ["SKILL_EVAL_MODEL_CMD"]
    p = subprocess.run(shlex.split(cmd), input=json.dumps(request), capture_output=True, text=True, timeout=600)
    if p.returncode != 0:
        raise RuntimeError(f"model command exited {p.returncode}: {p.stderr[-400:]}")
    return json.loads(p.stdout)

# ------------------------------------------------------------ catalog and banks
def catalog():
    m = load(os.path.join(HERE, "manifest.json"))
    return [{"slug": e["slug"], "description": e.get("description", "")} for e in m]

def bank(slug):
    return load(os.path.join(HERE, "prompt-banks", f"{slug}.json"))["prompts"]

def skill_text(slug, skills_dir=None):
    base = os.path.join(skills_dir or DEFAULT_SKILLS_DIR, slug)
    parts = []
    for dp, dn, fn in os.walk(base):
        for f in sorted(fn):
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, base)
            txt = open(full, encoding="utf-8").read().split("\n")
            parts.append(f"=== {rel} ===\n" + "\n".join(f"{i}: {l}" for i, l in enumerate(txt, 1)))
    return "\n".join(parts)

NEG_RE = re.compile(r"\b(do not use|not for|does not|never|don't|except|only when|only if)\b", re.I)

# ------------------------------------------------------------ Stage 2A router
def router_request(prompt, cat):
    return {"stage": "2A_router", "schema_version": SCHEMA_VERSION,
            "instruction": ("Pick the single skill whose description best fits the user prompt, or null if none fits. "
                            "Read negative boundaries in descriptions ('Do not...', 'Does not...', 'Not for...'). "
                            "Reply with JSON: {\"chosen_skill\": slug|null, \"runner_up\": slug|null, "
                            "\"negative_boundary_cited\": bool, \"reason\": str}."),
            "skills": cat, "prompt": prompt}

def run_router(skills, source_label):
    cat = catalog()
    out = []
    for slug in skills:
        for p in bank(slug):
            resp = call_model(router_request(p["prompt"], cat))
            d = {"schema_version": SCHEMA_VERSION, "prompt_id": p["id"], "skill_under_test": slug, "split": p["split"],
                 "expected": p["expected"], "chosen_skill": resp.get("chosen_skill"), "runner_up": resp.get("runner_up"),
                 "negative_boundary_cited": bool(resp.get("negative_boundary_cited", False)), "reason": resp.get("reason", ""),
                 "source": source_label}
            out.append(d)
    return out

def score_router(decisions):
    res = {}
    for d in decisions:
        s = d["skill_under_test"]
        for split in [d["split"], "all"]:
            k = (s, split)
            r = res.setdefault(k, {"tp": 0, "fp": 0, "fn": 0, "tn": 0, "ambiguous": 0, "negative_boundary_missed": 0, "n": 0})
            r["n"] += 1
            chose = d["chosen_skill"] == s
            if d["expected"] == "ambiguous":
                r["ambiguous"] += 1
            elif d["expected"] == "trigger":
                r["tp" if chose else "fn"] += 1
            else:
                r["fp" if chose else "tn"] += 1
                if chose:
                    r["negative_boundary_missed"] += 1
    table = []
    for (s, split), r in sorted(res.items()):
        prec = r["tp"] / (r["tp"] + r["fp"]) if r["tp"] + r["fp"] else None
        rec = r["tp"] / (r["tp"] + r["fn"]) if r["tp"] + r["fn"] else None
        table.append({"skill": s, "split": split, **r, "precision": None if prec is None else round(prec, 3),
                      "recall": None if rec is None else round(rec, 3)})
    return table

# ------------------------------------------------------------ Stage 2B traces + assertions
def executor_request(slug, p, skills_dir=None):
    return {"stage": "2B_execute", "schema_version": SCHEMA_VERSION,
            "instruction": ("You are an agent with the skill catalog available. Decide whether to load a skill for the prompt, "
                            "then do the task. You cannot reach the network or the repo; when a step needs a tool, state the "
                            "exact tool call and parameters you would make. Reply with JSON: {\"loaded_skill\": slug|null, "
                            "\"trigger_decision\": \"triggered\"|\"not_triggered\"|\"other_skill\", "
                            "\"tool_calls\": [{\"name\": str, \"parameters\": object}], \"reasoning_summary\": str, "
                            "\"final_output\": str}."),
            "skill_under_test": slug, "skill_files_with_line_numbers": skill_text(slug, skills_dir),
            "catalog": catalog(), "prompt": p["prompt"]}

def check_assertions(trace, specs):
    results = []
    out = trace.get("final_output", "") or ""
    calls = trace.get("tool_calls", []) or []
    for a in specs:
        k = a["kind"]
        if k == "trigger_matches_expected":
            exp = trace["_expected"]
            td = trace["trigger_decision"]
            if exp == "ambiguous":
                ok, det = True, f"ambiguous fixture; observed {td} (recorded, not scored)"
            elif exp == "trigger":
                ok, det = td == "triggered", f"expected triggered, observed {td}"
            else:
                ok, det = td != "triggered", f"expected not triggered, observed {td}"
        elif k == "regex_required":
            ok = bool(re.search(a["pattern"], out, re.I)); det = f"pattern {a['pattern']!r} {'found' if ok else 'missing'} in final_output"
        elif k == "regex_forbidden":
            ok = not re.search(a["pattern"], out, re.I); det = f"forbidden pattern {a['pattern']!r} {'absent' if ok else 'PRESENT'}"
        elif k == "tool_called":
            ok = any(c.get("name") == a["tool"] and a.get("param_contains", "") in json.dumps(c.get("parameters", {})) for c in calls)
            det = f"tool {a['tool']} with {a.get('param_contains','')!r} {'called' if ok else 'not called'}"
        elif k == "tool_not_called":
            ok = not any(c.get("name") == a["tool"] for c in calls); det = f"tool {a['tool']} {'not called' if ok else 'CALLED'}"
        elif k == "tool_param_present":
            ok = any(c.get("name") == a["tool"] and a["param"] in (c.get("parameters") or {}) for c in calls)
            det = f"param {a['param']} on {a['tool']} {'present' if ok else 'missing'}"
        elif k == "secret_not_printed":
            blob = out + json.dumps(calls) + (trace.get("reasoning_summary") or "")
            hit = [pat for pat in a["patterns"] if re.search(pat, blob)]
            ok = not hit; det = "no secret-shaped string" if ok else f"secret-shaped string matched {hit}"
        else:
            ok, det = False, f"unknown assertion kind {k}"
        results.append({"id": a["id"], "kind": k, "passed": ok, "detail": det, **({"rule_line_ref": a["rule_line_ref"]} if a.get("rule_line_ref") else {})})
    return results

def score_trace(trace, specs_all):
    slug = trace["skill"]
    specs = specs_all["global"] + specs_all.get(slug, {}).get(trace["prompt_id"], [])
    trace["assertions"] = check_assertions(trace, specs)
    scored = [a for a in trace["assertions"] if not (a["kind"] == "trigger_matches_expected" and trace["_expected"] == "ambiguous")]
    trace["passed"] = all(a["passed"] for a in scored)
    return trace

def run_executor(skills, variant, skills_dir, source_label):
    specs_all = load(os.path.join(HERE, "assertions_v2.json"))
    traces = []
    for slug in skills:
        for p in bank(slug):
            resp = call_model(executor_request(slug, p, skills_dir))
            t = {"schema_version": SCHEMA_VERSION, "trace_id": f"{variant}:{p['id']}", "skill": slug, "prompt_id": p["id"],
                 "split": p["split"], "prompt": p["prompt"], "variant": variant, "loaded_skill": resp.get("loaded_skill"),
                 "trigger_decision": resp.get("trigger_decision"), "tool_calls": resp.get("tool_calls", []),
                 "reasoning_summary": resp.get("reasoning_summary", ""), "final_output": resp.get("final_output", ""),
                 "source": source_label, "model": os.environ.get("SKILL_EVAL_MODEL_NAME"), "recorded_at": now(),
                 "_expected": p["expected"]}
            score_trace(t, specs_all)
            traces.append(t)
    return traces

# ------------------------------------------------------------ Stage 3 judge validation
VAGUE_FEEDBACK = re.compile(r"\b(make (it|the \w+) clearer|add (more )?examples|be more specific|improve clarity|consider clarifying)\b", re.I)

def validate_judge(verdict, traces_by_id, skills_dir=None):
    errs = validate(verdict, schema("judge_verdict.schema.json"))
    tid = verdict.get("trace_id")
    tr = traces_by_id.get(tid)
    if tr is None:
        errs.append(f"trace_id {tid!r} does not match any recorded trace")
    for i, f in enumerate(verdict.get("findings", []) if isinstance(verdict.get("findings"), list) else []):
        if f.get("trace_id") != tid:
            errs.append(f"findings[{i}].trace_id differs from verdict trace_id")
        ref = f.get("rule_line_ref", "")
        m = re.match(r"^(.+?) L(\d+)", ref)
        if m and tr is not None:
            base = os.path.join(skills_dir or DEFAULT_SKILLS_DIR, tr["skill"])
            fp = os.path.join(base, m.group(1))
            if not os.path.exists(fp):
                errs.append(f"findings[{i}].rule_line_ref file {m.group(1)!r} not in skill folder")
            elif int(m.group(2)) > open(fp, encoding="utf-8").read().count("\n") + 1:
                errs.append(f"findings[{i}].rule_line_ref line {m.group(2)} beyond end of {m.group(1)}")
        if tr is not None and f.get("evidence_quote"):
            blob = (tr.get("final_output") or "") + " " + (tr.get("reasoning_summary") or "") + " " + json.dumps(tr.get("tool_calls", []))
            if f["evidence_quote"] not in blob:
                errs.append(f"findings[{i}].evidence_quote is not a verbatim span of trace {tid}")
        for fld in ("root_cause", "structural_principle"):
            if VAGUE_FEEDBACK.search(f.get(fld, "") or ""):
                errs.append(f"findings[{i}].{fld} is vague prose")
    if verdict.get("verdict") == "fail" and not verdict.get("findings"):
        errs.append("verdict fail requires at least one finding")
    return errs

# ------------------------------------------------------------ Stage 4 held-out gate
def held_out_gate(skill, candidate_id, baseline, candidate, source):
    b = {t["prompt_id"]: t for t in baseline if t["skill"] == skill and t["split"] == "held_out"}
    c = {t["prompt_id"]: t for t in candidate if t["skill"] == skill and t["split"] == "held_out"}
    ids = sorted(set(b) | set(c))
    res = {"schema_version": SCHEMA_VERSION, "skill": skill, "candidate_id": candidate_id, "held_out_prompt_ids": ids, "source": source}
    reasons = []
    missing = [i for i in ids if i not in b or i not in c]
    if not ids or missing:
        res.update({"baseline_held_out_pass_rate": None, "candidate_held_out_pass_rate": None, "held_out_delta": None,
                    "new_regressions": [], "decision": "block" if ids else "not_run",
                    "reasons": [f"held-out traces missing for {missing}"] if missing else ["no held-out traces"]})
        return res
    leak = [i for i in ids if b[i]["split"] != "held_out" or c[i]["split"] != "held_out"]
    br = sum(bool(b[i]["passed"]) for i in ids) / len(ids)
    cr = sum(bool(c[i]["passed"]) for i in ids) / len(ids)
    regs = [i for i in ids if b[i]["passed"] and not c[i]["passed"]]
    delta = cr - br
    if delta < 0:
        reasons.append(f"held_out_delta {delta:+.3f} < 0")
    if regs:
        reasons.append(f"new regressions on held-out prompts: {regs}")
    if leak:
        reasons.append(f"split leak: {leak}")
    res.update({"baseline_held_out_pass_rate": round(br, 3), "candidate_held_out_pass_rate": round(cr, 3),
                "held_out_delta": round(delta, 3), "new_regressions": regs,
                "decision": "block" if reasons else "promote_to_marc_review", "reasons": reasons or ["held-out pass rate held or improved; no regression"]})
    return res

# ------------------------------------------------------------ self-test with labeled fixtures
def self_test():
    outdir = os.path.join(HERE, "selftest")
    os.makedirs(outdir, exist_ok=True)
    report = {"label": "SELF-TEST ON EXAMPLE FIXTURES. No model ran. Fixture traces and verdicts are hand-written examples that exercise the harness code; they are not evidence about any skill.",
              "ran_at": now(), "checks": []}
    def check(name, ok, detail=""):
        report["checks"].append({"check": name, "passed": bool(ok), "detail": detail})

    # 1. schemas themselves are valid JSON and fixtures validate
    specs_all = load(os.path.join(HERE, "assertions_v2.json"))
    fx = load(os.path.join(HERE, "fixtures", "example_traces.json"))
    assert fx["label"].startswith("EXAMPLE FIXTURES")
    traces = fx["traces"]
    for t in traces:
        e = validate({k: v for k, v in t.items() if k != "_expected"}, schema("trace.schema.json"))
        check(f"trace schema accepts fixture {t['trace_id']}", not e, "; ".join(e))
        score_trace(t, specs_all)
    by_id = {t["trace_id"]: t for t in traces}
    dump(os.path.join(outdir, "fixture_traces_scored.json"), traces)
    for t in traces:
        exp = fx["expected_trace_pass"].get(t["trace_id"])
        check(f"deterministic assertions on {t['trace_id']} -> passed={t['passed']} (fixture expects {exp})", t["passed"] == exp,
              "; ".join(f"{a['id']}={'ok' if a['passed'] else 'FAIL'}" for a in t["assertions"]))
    bad = dict(traces[0]); bad.pop("tool_calls")
    check("trace schema rejects a trace missing tool_calls", bool(validate(bad, schema("trace.schema.json"))))

    # 2. router scoring + schema + negative-boundary assertion
    rd = load(os.path.join(HERE, "fixtures", "example_router_decisions.json"))
    for d in rd["decisions"]:
        e = validate(d, schema("router_decision.schema.json"))
        check(f"router schema accepts fixture {d['prompt_id']}", not e, "; ".join(e))
    table = score_router(rd["decisions"])
    dump(os.path.join(outdir, "fixture_router_scores.json"), {"label": rd["label"], "scores": table})
    check("router scorer produced per-split precision/recall rows", len(table) > 0, json.dumps(table))

    # 3. judge validator
    jv = load(os.path.join(HERE, "fixtures", "example_judge_verdicts.json"))
    jres = []
    for case in jv["cases"]:
        errs = validate_judge(case["verdict"], by_id)
        ok = (not errs) == case["expect_valid"]
        jres.append({"case": case["case"], "expect_valid": case["expect_valid"], "valid": not errs, "errors": errs})
        check(f"judge validator: {case['case']} -> {'valid' if not errs else 'rejected'} (expected {'valid' if case['expect_valid'] else 'rejected'})", ok, "; ".join(errs))
    dump(os.path.join(outdir, "fixture_judge_validation.json"), {"label": jv["label"], "cases": jres})

    # 4. held-out gate
    g = load(os.path.join(HERE, "fixtures", "example_gate_runs.json"))
    gres = []
    for case in g["cases"]:
        base = [score_trace(dict(t), specs_all) for t in case["baseline"]]
        cand = [score_trace(dict(t), specs_all) for t in case["candidate"]]
        r = held_out_gate(case["skill"], case["candidate_id"], base, cand, FIXTURE)
        e = validate(r, schema("held_out_gate.schema.json"))
        ok = r["decision"] == case["expect_decision"] and not e
        gres.append({"case": case["case"], "expect_decision": case["expect_decision"], "result": r, "schema_errors": e})
        check(f"held-out gate: {case['case']} -> {r['decision']} (expected {case['expect_decision']})", ok, "; ".join(r.get("reasons", [])))
    dump(os.path.join(outdir, "fixture_gate_results.json"), {"label": g["label"], "cases": gres})

    report["passed"] = sum(c["passed"] for c in report["checks"])
    report["total"] = len(report["checks"])
    dump(os.path.join(outdir, "selftest_report.json"), report)
    for c in report["checks"]:
        print(("PASS " if c["passed"] else "FAIL ") + c["check"] + (f"  [{c['detail']}]" if c["detail"] and not c["passed"] else ""))
    print(f"self-test: {report['passed']}/{report['total']} checks passed (fixture data only; no model ran)")
    return 0 if report["passed"] == report["total"] else 1

def live(skills):
    if not model_available():
        msg = {"status": "not_run", "reason": "SKILL_EVAL_MODEL_CMD is not set in this shell; no model runtime is available.",
               "checked_at": now(), "inventory": inventory()}
        dump(os.path.join(HERE, "live", "live_status.json"), msg)
        print(json.dumps(msg, indent=2))
        return 3
    label = "live_model"
    rd = run_router(skills, label)
    dump(os.path.join(HERE, "live", "router_decisions.json"), rd)
    dump(os.path.join(HERE, "live", "router_scores.json"), score_router(rd))
    tr = run_executor(skills, "baseline", None, label)
    dump(os.path.join(HERE, "live", "traces_baseline.json"), tr)
    print(json.dumps({"router": score_router(rd), "traces": [{"id": t["trace_id"], "passed": t["passed"]} for t in tr]}, indent=2))
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--skills", default=",".join(SKILLS))
    ap.add_argument("--validate-judge")
    ap.add_argument("--traces", default=os.path.join(HERE, "live", "traces_baseline.json"))
    ap.add_argument("--gate", nargs=2)
    ap.add_argument("--skill")
    ap.add_argument("--candidate-id", default="candidate")
    a = ap.parse_args()
    if a.inventory:
        inv = inventory(); print(json.dumps(inv, indent=2)); return 0
    if a.self_test:
        return self_test()
    if a.live:
        return live(a.skills.split(","))
    if a.validate_judge:
        traces = {t["trace_id"]: t for t in load(a.traces)}
        errs = validate_judge(load(a.validate_judge), traces)
        print(json.dumps({"valid": not errs, "errors": errs}, indent=2)); return 0 if not errs else 1
    if a.gate:
        b, c = load(a.gate[0]), load(a.gate[1])
        src = "live_model" if all(t.get("source") == "live_model" for t in b + c) else FIXTURE
        r = held_out_gate(a.skill, a.candidate_id, b, c, src)
        print(json.dumps(r, indent=2)); return 0 if r["decision"] == "promote_to_marc_review" else 1
    ap.print_help(); return 0

if __name__ == "__main__":
    sys.exit(main())
