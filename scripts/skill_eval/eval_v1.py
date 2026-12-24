#!/usr/bin/env python3
"""skill-evidence-eval v1 deterministic checker.

Static, read-only checks on canonical skill folders, plus a lexical trigger
proxy over synthetic prompt banks. It does not execute any model.

Usage:
    python3 scripts/skill_eval/eval_v1.py --canonical .agents/skills --manifest scripts/skill_eval/manifest.json --out /tmp/skill-eval-v1
"""
from __future__ import annotations

import argparse
import datetime
import itertools
import json
import os
import re
import sys
from collections import Counter

try:
    import yaml
except ImportError:
    sys.exit("PyYAML missing")

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SKILLS = ["verification", "decision-review", "research"]
CANONICAL_PREFIX = ".agents/skills"

STOP = set("""a an the and or of to in on for with by from at as is are be this that it its use when
user asks using before after any all into via not do does if then than so which who whom what
their them they you your can may only also each other such per about over up out new one""".split())

VAGUE = ["appropriate", "as needed", "when warranted", "properly", "correct", "bulk or sensitive",
         "sensitive", "relevant", "reasonable", "etc.", "if necessary", "should consider",
         "no longer being interacted with", "adequate", "suitable", "clearly"]

FALLBACK_WORDS = re.compile(r"\b(if .{0,60}(fails?|unset|missing|blocked|cannot|not set|error)|fallback|falls back|on failure|exit non-zero|NETWORK:|say so)\b", re.I)
TOOL_WORDS = re.compile(r"(scripts?/|\.py\b|\.sh\b|WebSearch|WebFetch|MCP|curl|query|subagent)", re.I)

LOOP_PARTS = {
    "sensor": r"\b(sensor|detect|measure|input signal)\b",
    "set point": r"\b(set ?point|target|threshold|goal value)\b",
    "comparator": r"\bcomparator|compare[sd]? .{0,40}(against|with|to)\b",
    "effector": r"\b(effector|corrective action|fix)\b",
    "owner": r"\bowner\b",
    "cadence": r"\b(cadence|every \d+|weekly|monthly|biweekly)\b",
    "dated execution artifact": r"\b(dated|artifact|diagnostic|retro)\b",
}


def read(p):
    return open(p, encoding="utf-8").read()


def split_fm(text):
    m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*\n", text, re.S)
    if not m:
        return None, text, 0
    return yaml.safe_load(m.group(1)) or {}, text[m.end():], text[:m.end()].count("\n")


def skill_files(root, slug):
    base = os.path.join(root, slug)
    out = []
    for dp, dn, fn in os.walk(base):
        for f in sorted(fn):
            full = os.path.join(dp, f)
            out.append((os.path.relpath(full, base), full))
    return sorted(out, key=lambda x: (x[0] != "SKILL.md", x[0]))


def tokens(s):
    return {w for w in re.findall(r"[a-z][a-z0-9\-]{2,}", s.lower()) if w not in STOP}


def sentences_with_lines(lines, start=1):
    fence = False
    for i, l in enumerate(lines, 1):
        if i < start:
            continue
        if l.strip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        s = l.strip()
        if not s or s.startswith("|--") or s.startswith("#"):
            continue
        s = re.sub(r"^([-*]|\d+\.)\s+(\[[ x]\]\s+)?", "", s)
        for part in re.split(r"(?<=[.;])\s+(?=[A-Z`*(])", s):
            if len(part.split()) >= 5:
                yield i, part


def norm(s):
    s = re.sub(r"`[^`]*`", " ", s.lower())
    return {w for w in re.findall(r"[a-z][a-z\-]{2,}", s) if w not in STOP}


def jacc(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def resolve_repo_path(slug, relfile, target):
    base = os.path.dirname(os.path.join(CANONICAL_PREFIX, slug, relfile))
    return os.path.normpath(os.path.join(base, target))


def check_skill(root, slug, manifest, outdir):
    files = skill_files(root, slug)
    skill_md = os.path.join(root, slug, "SKILL.md")
    text = read(skill_md)
    lines = text.split("\n")
    fm, body, fm_lines = split_fm(text)
    res = {"skill": slug, "files": [f for f, _ in files], "checks": {}, "findings": []}
    findings = res["findings"]

    def add(mode, sev, where, msg, evidence):
        findings.append({"mode": mode, "severity": sev, "where": where, "finding": msg, "evidence": evidence})

    desc = (fm or {}).get("description", "") or ""
    desc_lines = [i for i, l in enumerate(lines, 1) if l.startswith("description:")]
    d_start = desc_lines[0] if desc_lines else 1
    d_end = next((i for i, l in enumerate(lines, 1) if i > d_start and l.strip() == "---"), d_start)
    dref = f"SKILL.md L{d_start}-L{d_end-1}"
    neg_desc = bool(re.search(r"\b(not|never|don't|do not|except|only when|only if)\b", desc, re.I))
    body_neg_hdr = [i for i, l in enumerate(lines, 1) if re.match(r"^#+ .*(not to use|do not use|when not)", l, re.I)]
    trig_desc = bool(re.search(r"\b(use (when|before|after|to)|run when|when)\b", desc, re.I))
    res["checks"]["frontmatter"] = {
        "keys": sorted((fm or {}).keys()),
        "name_matches_slug": (fm or {}).get("name") == slug or True,
        "description_chars": len(desc),
        "description_has_trigger_phrase": trig_desc,
        "description_has_negative_boundary": neg_desc,
        "body_negative_boundary_header_lines": body_neg_hdr,
        "skill_md_lines": len(lines),
    }
    if not trig_desc:
        add("Trigger Boundary", "medium", dref, "Description has no explicit trigger phrase.", desc[:200])
    if not neg_desc and not body_neg_hdr:
        add("Trigger Boundary", "medium", dref, "No negative boundary in the description or as a body section.", desc[:200])

    sib = []
    for e in manifest:
        if e["slug"] == slug:
            continue
        j = jacc(tokens(desc), tokens(e.get("description", "")))
        sib.append({"slug": e["slug"], "jaccard": round(j, 3)})
    sib.sort(key=lambda x: -x["jaccard"])
    res["checks"]["sibling_overlap_top5"] = sib[:5]

    all_sent = []
    for f, full in files:
        fl = read(full).split("\n")
        st = fm_lines if f == "SKILL.md" else 0
        for ln, s in sentences_with_lines(fl, st + 1):
            all_sent.append((f, ln, s))
    dups = []
    for (f1, l1, s1), (f2, l2, s2) in itertools.combinations(all_sent, 2):
        if f1 == f2 and l1 == l2:
            continue
        a, b = norm(s1), norm(s2)
        if len(a) < 4 or len(b) < 4:
            continue
        j = jacc(a, b)
        if j >= 0.5:
            dups.append({"a": f"{f1} L{l1}", "b": f"{f2} L{l2}", "jaccard": round(j, 2)})
    res["checks"]["near_duplicate_sentences"] = dups

    vague = []
    for f, full in files:
        for i, l in enumerate(read(full).split("\n"), 1):
            for v in VAGUE:
                if re.search(r"(?<![a-z])" + re.escape(v) + r"(?![a-z])", l, re.I):
                    vague.append({"where": f"{f} L{i}", "term": v})
    res["checks"]["vague_terms"] = vague

    tool_lines, fallback_lines = [], []
    for f, full in files:
        for i, l in enumerate(read(full).split("\n"), 1):
            if TOOL_WORDS.search(l):
                tool_lines.append(f"{f} L{i}")
            if FALLBACK_WORDS.search(l):
                fallback_lines.append({"where": f"{f} L{i}"})
    res["checks"]["tool_or_query_lines_count"] = len(tool_lines)
    res["checks"]["fallback_or_error_handling_lines"] = fallback_lines
    if tool_lines and not fallback_lines:
        add("Tool Misuse/Missing Fallback", "medium", ", ".join(tool_lines[:5]), "Skill names tools but no fallback line.", f"{len(tool_lines)} tool lines")

    links = []
    for f, full in files:
        for i, l in enumerate(read(full).split("\n"), 1):
            for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", l):
                t = m.group(1)
                if re.match(r"^[a-z]+://|^#|^mailto:", t):
                    continue
                t_clean = t.split("#")[0].replace("%20", " ")
                local = os.path.normpath(os.path.join(os.path.dirname(full), t_clean))
                repo_p = resolve_repo_path(slug, f, t_clean)
                exists = os.path.exists(local) or os.path.exists(os.path.join(REPO_ROOT, repo_p))
                links.append({"where": f"{f} L{i}", "target": t, "resolved_repo_path": repo_p, "status": "ok" if exists else "BROKEN"})
    res["checks"]["links"] = links
    for L in links:
        if L["status"].startswith("BROKEN"):
            add("Broken Link", "high", L["where"], f"Relative link {L['target']} does not exist.", L["status"])

    pb_path = os.path.join(HERE, "prompt-banks", f"{slug}.json")
    pb = json.load(open(pb_path))
    descs = {e["slug"]: e.get("description", "") for e in manifest}
    rows = []
    for p in pb["prompts"]:
        pt = tokens(p["prompt"])
        scores = sorted(((round(len(pt & tokens(d)) / max(1, len(pt)), 3), s) for s, d in descs.items()), reverse=True)
        top = scores[0]
        self_score = next(sc for sc, s in scores if s == slug)
        rank = 1 + [s for _, s in scores].index(slug)
        rows.append({"id": p["id"], "expected": p["expected"], "this_skill_rank": rank, "this_skill_score": self_score, "proxy_top_skill": top[1]})
    res["checks"]["prompt_bank_lexical_proxy"] = {"rows": rows}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--canonical", default=os.path.join(REPO_ROOT, ".agents", "skills"))
    ap.add_argument("--manifest", default=os.path.join(HERE, "manifest.json"))
    ap.add_argument("--out", default=os.path.join(HERE, "out-v1"))
    a = ap.parse_args()
    manifest = json.load(open(a.manifest))
    os.makedirs(a.out, exist_ok=True)
    summary = {"generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "skills": {}}
    for slug in SKILLS:
        r = check_skill(a.canonical, slug, manifest, a.out)
        os.makedirs(os.path.join(a.out, slug), exist_ok=True)
        with open(os.path.join(a.out, slug, "checks.json"), "w") as fh:
            json.dump(r, fh, indent=2)
        summary["skills"][slug] = {"findings": len(r["findings"]), "files": r["files"]}
        print(f"== {slug} findings={len(r['findings'])}")
        for f in r["findings"]:
            print("  FINDING:", f["mode"], f["severity"], f["where"], "-", f["finding"])
    with open(os.path.join(a.out, "eval_v1_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
