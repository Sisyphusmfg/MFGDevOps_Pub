#!/usr/bin/env python3
"""Example adapter for the SKILL_EVAL_MODEL_CMD hook (OpenAI-compatible chat completions over HTTPS).

Set SKILL_EVAL_MODEL_CMD="python3 /workspace/skill-eval-v2/model_adapter_example.py",
SKILL_EVAL_MODEL_ENDPOINT (e.g. https://api.x.ai/v1/chat/completions), SKILL_EVAL_MODEL_NAME,
and SKILL_EVAL_MODEL_API_KEY. The key is read from the environment and never printed.
Reads one harness request JSON on stdin, returns one JSON object on stdout.
NOT RUN in the v2 trial: no endpoint or key is exposed in Shell on this box.
"""
import json, os, sys, urllib.request

req = json.load(sys.stdin)
endpoint = os.environ["SKILL_EVAL_MODEL_ENDPOINT"]
key = os.environ["SKILL_EVAL_MODEL_API_KEY"]
model = os.environ["SKILL_EVAL_MODEL_NAME"]
body = {"model": model, "temperature": 0, "response_format": {"type": "json_object"},
        "messages": [{"role": "system", "content": req["instruction"]},
                     {"role": "user", "content": json.dumps({k: v for k, v in req.items() if k != "instruction"})}]}
r = urllib.request.Request(endpoint, data=json.dumps(body).encode(), method="POST",
                           headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
with urllib.request.urlopen(r, timeout=300) as resp:
    d = json.loads(resp.read())
sys.stdout.write(d["choices"][0]["message"]["content"])
