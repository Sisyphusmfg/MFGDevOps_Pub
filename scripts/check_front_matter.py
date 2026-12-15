#!/usr/bin/env python3
"""Check Markdown front matter against the v2 artifact header.

A file that starts with a `---` fence must load with yaml.safe_load.
That parse error fails the run outside the warning set.

On a pull request, pass the base SHA:

    python3 scripts/check_front_matter.py --base <base-sha>

Files added or changed since that base must satisfy the v2 header
(PUB-D-18 through PUB-D-26). Untouched files that miss the new rules
produce warnings. With no --base, compliance findings are warnings and
YAML parse errors still fail, so a full scan of main stays green.

This repository has no warning-only import trees. Paths under
`.cursor/`, `.agents/`, `.claude/`, and `scripts/tests/` are
parse-checked only. Their headers are skill, agent, rule, or fixture
headers. `CLAUDE.md`, `GEMINI.md`, and `.github/pull_request_template.md`
are host or GitHub stubs and are not artifacts (PUB-D-22).

Merged activity-log entries keep the header they were written with
(PUB-D-26).

Run from anywhere:

    python3 scripts/check_front_matter.py
    python3 scripts/check_front_matter.py --base origin/main
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("scripts/check_front_matter.py:1: PyYAML is not installed (yaml.safe_load)", file=sys.stderr)
    sys.exit(2)

REPO_ROOT = Path(__file__).resolve().parents[1]

# PUB-D-22: this repository has no import trees that stay warnings when edited.
WARNING_PREFIXES = ()

# Tooling headers, not artifact headers (PUB-D-22).
PARSE_ONLY_PREFIXES = (
    ".cursor/",
    ".agents/",
    ".claude/",
    "scripts/tests/",
)

# Host import stubs and the GitHub pull-request template (PUB-D-22).
NON_ARTIFACTS = {
    "CLAUDE.md",
    "GEMINI.md",
    ".github/pull_request_template.md",
}

ACTIVITY_DIR = "Persona/Agent_Activity_Log/"

REQUIRED_KEYS = (
    "title",
    "doc_type",
    "status",
    "last_updated",
    "contributed_by",
    "agent_grounding",
)

STATUS_VALUES = {
    "Draft",
    "Proposed",
    "Active",
    "Open",
    "Closed",
    "Superseded",
    "Archived",
}

# PUB-D-24 is the full allowed set. agent-instructions is the routing value for AGENTS.md.
DOC_TYPES = {
    "readme-index",
    "canonical-spec",
    "posiwid-design",
    "procedure",
    "checklist",
    "forensic-analysis",
    "decisions-log",
    "record",
    "update-request",
    "agent-instructions",
    "technology_brief",
    "pfmea",
    "facilitation-draft",
    "supernote_daily_notes",
    "goal-engagement",
    "goal-proposal",
    "session-log",
    "engineering-design",
    "executive-output",
    "spec-planned-update",
    "decision-record",
}

RETIRED_KEYS = {
    "Document Type",
    "Topic",
    "Contributed By",
    "Last Updated",
    "Status",
    "Persona",
    "Source",
    "Title",
}

ROUTING_NAMES = {"AGENTS.md", "INDEX.md", "DECISIONS.md", "README.md"}

# filename -> (doc_type, agent_grounding)  PUB-D-23
ROUTING_FIXED = {
    "README.md": ("readme-index", True),
    "INDEX.md": ("readme-index", True),
    "DECISIONS.md": ("decisions-log", False),
    "AGENTS.md": ("agent-instructions", False),
}


def is_warning_path(rel: str) -> bool:
    norm = rel.replace("\\", "/")
    return bool(WARNING_PREFIXES) and norm.startswith(WARNING_PREFIXES)


def is_parse_only(rel: str) -> bool:
    norm = rel.replace("\\", "/")
    return norm.startswith(PARSE_ONLY_PREFIXES) or norm in NON_ARTIFACTS


def tracked_markdown() -> list[str]:
    try:
        raw = subprocess.check_output(
            ["git", "ls-files", "-z", "--", "*.md"],
            cwd=REPO_ROOT,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as exc:
        err = exc.stderr.decode("utf-8", errors="replace").strip()
        print(f"scripts/check_front_matter.py:1: git ls-files failed: {err or exc.returncode}")
        sys.exit(2)
    return [part.decode("utf-8") for part in raw.split(b"\0") if part]


def commit_exists(ref: str) -> bool:
    result = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", ref + "^{commit}"],
        cwd=REPO_ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0


def resolve_base(base: str) -> str:
    """Return a commit this clone can diff."""
    if commit_exists(base):
        return base
    print(
        f"WARNING scripts/check_front_matter.py:1: "
        f"base {base} is not in this clone; comparing with origin/main"
    )
    fetch = subprocess.run(
        ["git", "fetch", "--no-tags", "origin", "main"],
        cwd=REPO_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if fetch.returncode != 0 or not commit_exists("origin/main"):
        err = fetch.stderr.decode("utf-8", errors="replace").strip()
        print(f"scripts/check_front_matter.py:1: cannot resolve base {base}: {err or fetch.returncode}")
        sys.exit(2)
    return "origin/main"


def git_diff(args: list[str]) -> bytes:
    try:
        return subprocess.check_output(args, cwd=REPO_ROOT, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as exc:
        err = exc.stderr.decode("utf-8", errors="replace").strip()
        print(f"scripts/check_front_matter.py:1: git diff failed: {err or exc.returncode}")
        sys.exit(2)


def changed_markdown(base: str) -> set[str]:
    """Markdown paths added or changed between base and HEAD."""
    base = resolve_base(base)
    spec = f"{base}...HEAD"
    try:
        raw = subprocess.check_output(
            ["git", "diff", "--name-status", "--diff-filter=ACMR", spec, "--", "*.md"],
            cwd=REPO_ROOT,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError:
        raw = git_diff(
            ["git", "diff", "--name-status", "--diff-filter=ACMR", base, "HEAD", "--", "*.md"]
        )
    changed: set[str] = set()
    for line in raw.decode("utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        path = parts[-1].replace("\\", "/")
        if path.endswith(".md"):
            changed.add(path)
    return changed


def front_matter_interior(text: str) -> tuple[str | None, str | None]:
    """Return (yaml_text, None) or (None, reason)."""
    if text.startswith("\ufeff"):
        text = text[1:]
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "no-front-matter"
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return "\n".join(lines[1:index]) + "\n", None
    return None, "unclosed"


def issue_line(exc: yaml.YAMLError) -> int:
    mark = getattr(exc, "problem_mark", None)
    if mark is None:
        return 1
    return int(mark.line) + 2


def issue_message(exc: yaml.YAMLError) -> str:
    problem = getattr(exc, "problem", None)
    if problem:
        return str(problem).splitlines()[0]
    text = str(exc).strip()
    return text.splitlines()[0] if text else "YAML parse error"


def _date_text(value: object) -> str:
    if hasattr(value, "isoformat") and not isinstance(value, (str, bool)):
        return value.isoformat()  # type: ignore[no-any-return]
    return str(value).strip()


def compliance_issues(rel: str, fm: object) -> list[str]:
    """Return v2 header problems for one parsed front-matter mapping."""
    if is_parse_only(rel):
        return []
    if not isinstance(fm, dict):
        return ["front matter is not a mapping"]

    problems: list[str] = []
    retired = [key for key in fm if key in RETIRED_KEYS]
    if retired:
        problems.append("retired front-matter keys: " + ", ".join(sorted(retired)))

    missing = [key for key in REQUIRED_KEYS if key not in fm or fm[key] in (None, "")]
    if missing:
        problems.append("missing required keys: " + ", ".join(missing))

    title = fm.get("title")
    if "title" in fm and title not in (None, "") and not isinstance(title, str):
        problems.append("title must be a string")

    doc_type = fm.get("doc_type")
    if isinstance(doc_type, str) and doc_type not in DOC_TYPES:
        problems.append(f"doc_type {doc_type!r} is not an allowed value")
    elif "doc_type" in fm and doc_type not in (None, "") and not isinstance(doc_type, str):
        problems.append("doc_type must be a string")

    status = fm.get("status")
    if isinstance(status, str) and status not in STATUS_VALUES:
        problems.append(
            f"status {status!r} is not one of {', '.join(sorted(STATUS_VALUES))}"
        )
    elif "status" in fm and status not in (None, "") and not isinstance(status, str):
        problems.append("status must be a string")

    if "last_updated" in fm and fm["last_updated"] not in (None, ""):
        text = _date_text(fm["last_updated"])
        if len(text) != 10 or text[4] != "-" or text[7] != "-" or not (
            text[:4].isdigit() and text[5:7].isdigit() and text[8:10].isdigit()
        ):
            problems.append("last_updated must be YYYY-MM-DD")

    contributed = fm.get("contributed_by")
    if (
        "contributed_by" in fm
        and contributed not in (None, "")
        and not isinstance(contributed, str)
    ):
        problems.append("contributed_by must be a string")

    grounding = fm.get("agent_grounding")
    if "agent_grounding" in fm and grounding not in (None, "") and not isinstance(grounding, bool):
        problems.append("agent_grounding must be true or false")

    name = rel.replace("\\", "/").rsplit("/", 1)[-1]
    if name in ROUTING_NAMES:
        expected_type, expected_grounding = ROUTING_FIXED[name]
        if fm.get("doc_type") != expected_type:
            problems.append(f"{name} doc_type must be {expected_type}")
        if fm.get("agent_grounding") is not expected_grounding:
            problems.append(f"{name} agent_grounding must be {str(expected_grounding).lower()}")
        if fm.get("status") != "Active":
            problems.append(f"{name} status must be Active")
        if "agent_maintenance" not in fm:
            problems.append(f"{name} requires agent_maintenance")
        elif not isinstance(fm.get("agent_maintenance"), bool):
            problems.append("agent_maintenance must be true or false")
        at_root = "/" not in rel.replace("\\", "/")
        domain = fm.get("domain")
        if at_root:
            if "domain" in fm:
                problems.append("a repo-root routing file omits domain")
        elif domain in (None, ""):
            problems.append("a routing file below the repo root requires domain")

    return problems


def emit(kind: str, path: str, line: int, message: str) -> None:
    prefix = "WARNING " if kind == "warning" else ""
    print(f"{prefix}{path}:{line}: {message}")
    if sys.stdout.isatty() is False and _github_actions():
        safe = message.replace("\n", " ").replace("%", "%25").replace("\r", "")
        print(f"::{kind} file={path},line={line}::{safe}")


def _github_actions() -> bool:
    return __import__("os").environ.get("GITHUB_ACTIONS") == "true"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--base",
        help="Git ref. Files changed since this ref are checked strictly. "
        "Omit to warn on compliance and still fail on YAML parse errors.",
    )
    args = parser.parse_args(argv)

    changed: set[str] | None
    if args.base:
        changed = changed_markdown(args.base)
    else:
        changed = None

    errors = 0
    warnings = 0
    parsed = 0
    skipped = 0
    activity_legacy = 0

    for rel in tracked_markdown():
        path = REPO_ROOT / rel
        strict = changed is not None and rel in changed and not is_warning_path(rel)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            kind = "warning" if is_warning_path(rel) or not strict else "error"
            emit(kind, rel, 1, f"cannot read file: {exc.strerror or exc}")
            if kind == "warning":
                warnings += 1
            else:
                errors += 1
            continue
        except UnicodeError as exc:
            kind = "warning" if is_warning_path(rel) or not strict else "error"
            emit(kind, rel, 1, f"not valid UTF-8: {exc}")
            if kind == "warning":
                warnings += 1
            else:
                errors += 1
            continue

        block, reason = front_matter_interior(text)
        if reason == "no-front-matter":
            if strict and not is_parse_only(rel):
                emit("error", rel, 1, "front matter is required")
                errors += 1
            else:
                skipped += 1
            continue
        if reason == "unclosed":
            kind = "warning" if is_warning_path(rel) else "error"
            emit(kind, rel, 1, "front matter has no closing ---")
            if kind == "warning":
                warnings += 1
            else:
                errors += 1
            continue

        try:
            fm = yaml.safe_load(block)
        except yaml.YAMLError as exc:
            kind = "warning" if is_warning_path(rel) else "error"
            emit(kind, rel, issue_line(exc), issue_message(exc))
            if kind == "warning":
                warnings += 1
            else:
                errors += 1
            continue
        parsed += 1

        problems = compliance_issues(rel, fm if fm is not None else {})
        if not problems:
            continue
        if strict:
            for problem in problems:
                emit("error", rel, 1, problem)
                errors += 1
            continue
        if rel.startswith(ACTIVITY_DIR) and (changed is None or rel not in changed):
            activity_legacy += 1
            continue
        for problem in problems:
            emit("warning", rel, 1, problem)
            warnings += 1

    if activity_legacy:
        emit(
            "warning",
            ACTIVITY_DIR,
            1,
            f"{activity_legacy} merged activity-log entries keep their header "
            "(PUB-D-26) and were not rewritten",
        )
        warnings += 1

    mode = f"strict on {len(changed)} changed markdown file(s)" if changed is not None else "warn-only compliance"
    print(
        f"Summary: {errors} errors, {warnings} warnings, "
        f"{parsed} parsed, {skipped} skipped (no front matter); {mode}"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
