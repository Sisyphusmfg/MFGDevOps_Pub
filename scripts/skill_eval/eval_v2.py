#!/usr/bin/env python3
"""skill-evidence-eval v2 deterministic checker (git-only).

Rule hygiene and live link verification against the local repository tree.
It does not query a database and does not run a model.

Usage:
    python3 scripts/skill_eval/eval_v2.py --skills-dir .agents/skills --out /tmp/skill-eval-v2
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import itertools
import json
import os
import posixpath
import re
import sys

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
         "adequate", "suitable", "clearly"]


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def read(p):
    return open(p, encoding="utf-8").read()


def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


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
        for part in re.split(r"(?<=[.;])\s+(?=[A-Z`*(])", s):
            if len(part.split()) >= 5:
                yield i, part


def norm(s):
    s = re.sub(r"`[^`]*`", " ", s.lower())
    return {w for w in re.findall(r"[a-z][a-z\-]{2,}", s) if w not in STOP}


def jacc(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def rule_hygiene(root, slug):
    files = skill_files(root, slug)
    text = read(os.path.join(root, slug, "SKILL.md"))
    lines = text.split("\n")
    fm, body, fm_lines = split_fm(text)
    desc = (fm or {}).get("description", "") or ""
    d_start = next((i for i, l in enumerate(lines, 1) if l.startswith("description:")), 1)
    d_end = next((i for i, l in enumerate(lines, 1) if i > d_start and l.strip() == "---"), d_start)
    dref = f"SKILL.md L{d_start}-L{d_end-1}"
    neg_desc = bool(re.search(r"\b(not|never|don't|do not|except|only when|only if)\b", desc, re.I))
    body_neg_hdr = [i for i, l in enumerate(lines, 1) if re.match(r"^#+ .*(not to use|do not use|when not)", l, re.I)]
    trig_desc = bool(re.search(r"\b(use (when|before|after|to)|run when|when)\b", desc, re.I))
    findings = []
    if not neg_desc and not body_neg_hdr:
        findings.append({"mode": "Trigger Boundary", "severity": "medium", "where": dref,
                         "finding": "No negative boundary in the description or as a body section."})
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
    vague = []
    for f, full in files:
        fence = False
        for i, l in enumerate(read(full).split("\n"), 1):
            if l.strip().startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            for v in VAGUE:
                if re.search(r"(?<![a-z])" + re.escape(v) + r"(?![a-z])", l, re.I):
                    vague.append({"where": f"{f} L{i}", "term": v})
    return {
        "files": [f for f, _ in files],
        "frontmatter": {"description_has_trigger_phrase": trig_desc, "description_has_negative_boundary": neg_desc,
                        "body_negative_boundary_header_lines": body_neg_hdr, "skill_md_lines": len(lines)},
        "near_duplicate_sentences": dups,
        "vague_terms": vague,
        "findings": findings,
    }


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BACKTICK_PATH_RE = re.compile(r"`((?:scripts|\.cursor|\.agents|\.github|Persona|Workstreams|Reference|Inbox)/[^\s`]*(?: [^\s`]+)*)`")


def local_tree():
    paths, dirs = set(), set()
    for dp, dn, fn in os.walk(REPO_ROOT):
        rel_dir = os.path.relpath(dp, REPO_ROOT)
        if rel_dir == ".":
            rel_dir = ""
        if rel_dir:
            dirs.add(rel_dir.replace("\\", "/"))
        dn[:] = [d for d in dn if d not in {".git", "node_modules", "__pycache__"}]
        for f in fn:
            rel = os.path.join(rel_dir, f).replace("\\", "/") if rel_dir else f
            paths.add(rel)
    return paths, dirs


def verify_links(root, slug, tree_paths, tree_dirs):
    out = []
    for f, full in skill_files(root, slug):
        base = posixpath.dirname(posixpath.join(CANONICAL_PREFIX, slug, f))
        fence = False
        for i, l in enumerate(read(full).split("\n"), 1):
            if l.strip().startswith("```"):
                fence = not fence
                continue
            for m in LINK_RE.finditer(l):
                t = m.group(1)
                if re.match(r"^[a-z]+:|^#", t):
                    continue
                tc = t.split("#")[0].replace("%20", " ")
                rp = posixpath.normpath(posixpath.join(base, tc))
                exists = rp in tree_paths or rp in tree_dirs or os.path.exists(os.path.join(os.path.dirname(full), tc))
                out.append({"where": f"{f} L{i}", "target": t, "resolved_repo_path": rp,
                            "status": "ok" if exists else "BROKEN"})
            if fence:
                continue
            for m in BACKTICK_PATH_RE.finditer(l):
                p = m.group(1).rstrip(".,;:")
                if "*" in p or "<" in p:
                    continue
                exists = p in tree_paths or p in tree_dirs
                out.append({"where": f"{f} L{i}", "target": p, "resolved_repo_path": p,
                            "status": "ok" if exists else "BROKEN"})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skills-dir", default=os.path.join(REPO_ROOT, ".agents", "skills"))
    ap.add_argument("--out", default=os.path.join(HERE, "out-v2"))
    a = ap.parse_args()
    tree_paths, tree_dirs = local_tree()
    os.makedirs(a.out, exist_ok=True)
    summary = {"generated_at": now_iso(), "skills": {}}
    for slug in SKILLS:
        sd = os.path.join(a.out, slug)
        os.makedirs(sd, exist_ok=True)
        hyg = rule_hygiene(a.skills_dir, slug)
        links = verify_links(a.skills_dir, slug, tree_paths, tree_dirs)
        findings = list(hyg["findings"])
        for L in links:
            if L["status"].startswith("BROKEN"):
                findings.append({"mode": "Broken Link", "severity": "high", "where": L["where"],
                                 "finding": f"{L['target']} resolves to {L['resolved_repo_path']}, not in the tree."})
        out = {"skill": slug, "generated_at": now_iso(), "rule_hygiene": hyg, "links_live": links, "findings": findings}
        json.dump(out, open(os.path.join(sd, "checks_v2.json"), "w"), indent=2)
        summary["skills"][slug] = {"findings": len(findings), "broken_links": sum(1 for L in links if L["status"].startswith("BROKEN"))}
        print(f"== {slug} findings={len(findings)}")
        for f in findings:
            print("  FINDING:", f["mode"], f["severity"], f["where"], "-", f["finding"])
    json.dump(summary, open(os.path.join(a.out, "eval_v2_summary.json"), "w"), indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
