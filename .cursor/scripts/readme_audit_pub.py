#!/usr/bin/env python3
"""Public-repo README drift prevention audit.

LIVE_SCOPES is the single canonical live-domain list for this repository.

Usage (repo root):
    python3 .cursor/scripts/readme_audit_pub.py --live-only
    python3 .cursor/scripts/readme_audit_pub.py --live-only --base <ref>
    python3 .cursor/scripts/readme_audit_pub.py --print-scopes

`--live-only` checks each live domain INDEX register (0 missing, 0 unregistered)
and flags a stale decision ceiling on the root README and each live domain
README. `--base <ref>` also fails when a substantively changed Markdown file
has an INDEX row date older than its last_updated, and when a changed
registered non-Markdown file has an INDEX row date older than the pull-request
date. Header-only Markdown edits that leave last_updated unchanged are exempt.

Rollback: revert the pull request that added this file.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime
from io import StringIO
from pathlib import Path
from zoneinfo import ZoneInfo

REPO_ROOT = Path(__file__).resolve().parents[2]

# Single canonical live-domain list for this repository.
LIVE_SCOPES: tuple[str, ...] = (
    "Persona",
    "Reference",
    "Workstreams/Sisyphusdev_Site",
    "Workstreams/POSIWID_Analysis",
    "Workstreams/Goal_Agent",
    "Workstreams/Blog",
    "Workstreams/Product_Lifecycle",
)

# Code folders owned by live domains. A folder-level INDEX row covers children.
CODE_SCOPES: tuple[str, ...] = ("scripts",)

INDEX_NAME = "INDEX.md"
SKIP_DIR_NAMES = {
    ".git",
    "__pycache__",
    "node_modules",
    "Agent_Activity_Log",
}
REGISTER_HEADINGS = (
    r"## Document register \(on-disk\)",
    r"## Post register",
    r"## Agent layer register \(outside this folder, owned here\)",
    r"## Analysis register",
    r"## Engagement register",
)
LINK_RE = re.compile(r"\[`?([^`\]]+)`?\]\(((?:[^()]|\([^()]*\))+)\)")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DECISION_ID_RE = re.compile(
    r"\b([A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*)-D-(\d+)\b"
)
CEILING_RANGE_RE = re.compile(
    r"\b([A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*)-D-(\d+)\s+"
    r"(?:through|to)\s+"
    r"(?:\1-D-)?(\d+)\b",
    re.IGNORECASE,
)
CEILING_BOUND_RE = re.compile(
    r"\bthrough\s+([A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*)-D-(\d+)\b",
    re.IGNORECASE,
)
FRONT_MATTER_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$")
NY = ZoneInfo("America/New_York")


@dataclass
class RegisterRow:
    path: str
    date: str
    index: str
    is_dir: bool = False


@dataclass
class AuditResult:
    missing: list[str] = field(default_factory=list)
    unregistered: list[str] = field(default_factory=list)
    ceilings: list[str] = field(default_factory=list)
    freshness: list[str] = field(default_factory=list)

    @property
    def failed(self) -> bool:
        return bool(self.missing or self.unregistered or self.ceilings or self.freshness)


def live_scope_paths(root: Path) -> list[Path]:
    return [root / scope for scope in LIVE_SCOPES]


def should_skip(path: Path, root: Path) -> bool:
    try:
        parts = path.relative_to(root).parts
    except ValueError:
        parts = path.parts
    return any(part in SKIP_DIR_NAMES for part in parts)


def extract_register_section(index_text: str) -> str:
    parts: list[str] = []
    for heading in REGISTER_HEADINGS:
        match = re.search(
            heading + r"\s*(.*?)(?=\n## |\Z)",
            index_text,
            re.DOTALL | re.IGNORECASE,
        )
        if match:
            parts.append(match.group(1))
    return "\n".join(parts)


def _normalize_rel(path: Path, root: Path) -> str | None:
    try:
        return str(path.resolve().relative_to(root.resolve())).replace("\\", "/")
    except ValueError:
        return None


def parse_register_rows(index_path: Path, root: Path) -> list[RegisterRow]:
    text = index_path.read_text(encoding="utf-8")
    section = extract_register_section(text)
    index_rel = _normalize_rel(index_path, root) or str(index_path)
    rows: list[RegisterRow] = []
    for line in section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        if cells[0].lower() in {"file", "---"} or set(cells[0]) <= {"-"}:
            continue
        link = LINK_RE.search(cells[0])
        if not link:
            continue
        target = link.group(2).split("#")[0].replace("%20", " ").strip()
        if not target or target.startswith("http"):
            continue
        resolved = (index_path.parent / target).resolve()
        rel = _normalize_rel(resolved, root)
        if rel is None:
            continue
        date_cell = ""
        for cell in cells[1:]:
            if DATE_RE.match(cell):
                date_cell = cell
                break
        rows.append(
            RegisterRow(
                path=rel.rstrip("/"),
                date=date_cell,
                index=index_rel,
                is_dir=target.endswith("/") or resolved.is_dir(),
            )
        )
    return rows


def collect_register_map(root: Path) -> dict[str, RegisterRow]:
    registered: dict[str, RegisterRow] = {}
    for scope in LIVE_SCOPES:
        index_path = root / scope / INDEX_NAME
        if not index_path.is_file():
            continue
        for row in parse_register_rows(index_path, root):
            registered[row.path] = row
    return registered


def is_registered(rel: str, registered: dict[str, RegisterRow]) -> bool:
    if rel in registered:
        return True
    parts = rel.split("/")
    for i in range(1, len(parts)):
        ancestor = "/".join(parts[:i])
        row = registered.get(ancestor)
        if row and row.is_dir:
            return True
        folder = registered.get(ancestor)
        if folder is None:
            # A folder row may be stored without is_dir if the path was a file at parse time.
            candidate = registered.get(ancestor)
            if candidate and candidate.is_dir:
                return True
    # Directory coverage: any registered directory prefix.
    for path, row in registered.items():
        if row.is_dir and (rel == path or rel.startswith(path + "/")):
            return True
    return False


def covering_row(rel: str, registered: dict[str, RegisterRow]) -> RegisterRow | None:
    if rel in registered:
        return registered[rel]
    best: RegisterRow | None = None
    best_len = -1
    for path, row in registered.items():
        if row.is_dir and (rel == path or rel.startswith(path + "/")):
            if len(path) > best_len:
                best = row
                best_len = len(path)
    return best


def list_scope_files(root: Path, scope: str) -> list[str]:
    base = root / scope
    files: list[str] = []
    if not base.is_dir():
        return files
    for path in sorted(base.rglob("*")):
        if not path.is_file():
            continue
        if should_skip(path, root):
            continue
        rel = _normalize_rel(path, root)
        if rel:
            files.append(rel)
    return files


def audit_registers(root: Path) -> tuple[list[str], list[str]]:
    registered = collect_register_map(root)
    missing: list[str] = []
    unregistered: list[str] = []

    for rel, row in sorted(registered.items()):
        candidate = root / rel
        if not candidate.exists():
            missing.append(f"{row.index}: missing {rel}")

    on_disk: set[str] = set()
    for scope in LIVE_SCOPES:
        index_path = root / scope / INDEX_NAME
        if not index_path.is_file():
            missing.append(f"{scope}: missing {scope}/{INDEX_NAME}")
            continue
        scope_registered = {
            row.path: row for row in parse_register_rows(index_path, root)
        }
        for rel in list_scope_files(root, scope):
            on_disk.add(rel)
            if not is_registered(rel, scope_registered) and not is_registered(rel, registered):
                unregistered.append(rel)

    for scope in CODE_SCOPES:
        for rel in list_scope_files(root, scope):
            on_disk.add(rel)
            if not is_registered(rel, registered):
                unregistered.append(rel)

    return sorted(set(missing)), sorted(set(unregistered))


def read_front_matter(path: Path) -> dict[str, str]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return {}
    return parse_front_matter(text)


def parse_front_matter(text: str) -> dict[str, str]:
    if text.startswith("\ufeff"):
        text = text[1:]
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        match = FRONT_MATTER_KEY.match(line)
        if match:
            meta[match.group(1).strip()] = match.group(2).strip().strip("'\"")
    return meta


def split_front_matter(text: str) -> tuple[str, str]:
    if text.startswith("\ufeff"):
        text = text[1:]
    if not text.startswith("---"):
        return "", text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return "", text
    return parts[1], parts[2]


def highest_adopted_by_prefix(root: Path) -> dict[str, int]:
    highest: dict[str, int] = {}
    decision_files = list(root.glob("**/DECISIONS.md"))
    for path in decision_files:
        if should_skip(path, root):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) < 4:
                continue
            status = cells[3].lower() if len(cells) >= 4 else ""
            # Five-column: Date, Decision, Rationale, Status, Superseded by
            if len(cells) >= 5:
                status = cells[3].lower()
            if status != "adopted":
                continue
            match = DECISION_ID_RE.search(cells[1] if len(cells) > 1 else "")
            if not match:
                continue
            prefix, number = match.group(1), int(match.group(2))
            highest[prefix] = max(highest.get(prefix, 0), number)
    return highest


def readme_paths(root: Path) -> list[Path]:
    paths = [root / "README.md"]
    for scope in LIVE_SCOPES:
        paths.append(root / scope / "README.md")
    return paths


def find_stale_ceilings(root: Path) -> list[str]:
    highest = highest_adopted_by_prefix(root)
    findings: list[str] = []
    for path in readme_paths(root):
        if not path.is_file():
            findings.append(f"{_normalize_rel(path, root)}: README is missing")
            continue
        rel = _normalize_rel(path, root) or str(path)
        text = path.read_text(encoding="utf-8")
        cited: list[tuple[str, int, str]] = []
        for match in CEILING_RANGE_RE.finditer(text):
            cited.append((match.group(1), int(match.group(3)), match.group(0)))
        for match in CEILING_BOUND_RE.finditer(text):
            cited.append((match.group(1), int(match.group(2)), match.group(0)))
        seen: set[tuple[str, int, str]] = set()
        for prefix, number, snippet in cited:
            key = (prefix, number, snippet)
            if key in seen:
                continue
            seen.add(key)
            top = highest.get(prefix)
            if top is None:
                continue
            if number < top:
                findings.append(
                    f"{rel}: stale decision ceiling '{snippet}' "
                    f"(highest adopted {prefix}-D-{top:02d})"
                )
    return findings


def git_ok(root: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def resolve_ref(root: Path, ref: str) -> str:
    proc = git_ok(root, ["rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"])
    if proc.returncode == 0 and proc.stdout.strip():
        return proc.stdout.strip()
    raise SystemExit(f"cannot resolve base ref {ref}")


def changed_paths(root: Path, base: str) -> list[str]:
    spec = f"{base}...HEAD"
    proc = git_ok(root, ["diff", "--name-only", "--diff-filter=ACMR", spec])
    if proc.returncode != 0:
        proc = git_ok(root, ["diff", "--name-only", "--diff-filter=ACMR", base, "HEAD"])
    if proc.returncode != 0:
        raise SystemExit(proc.stderr.strip() or "git diff failed")
    return [line.replace("\\", "/") for line in proc.stdout.splitlines() if line.strip()]


def file_at_ref(root: Path, ref: str, rel: str) -> str | None:
    proc = git_ok(root, ["show", f"{ref}:{rel}"])
    if proc.returncode != 0:
        return None
    return proc.stdout


def is_header_only_edit(old: str, new: str) -> bool:
    old_fm, old_body = split_front_matter(old)
    new_fm, new_body = split_front_matter(new)
    if old_body != new_body:
        return False
    old_meta = parse_front_matter(old)
    new_meta = parse_front_matter(new)
    return old_meta.get("last_updated", "") == new_meta.get("last_updated", "")


def pull_request_date(root: Path, override: str | None = None) -> str:
    if override:
        return override
    proc = git_ok(root, ["log", "-1", "--format=%cI", "HEAD"])
    if proc.returncode == 0 and proc.stdout.strip():
        stamp = proc.stdout.strip()
        try:
            parsed = datetime.fromisoformat(stamp)
            return parsed.astimezone(NY).date().isoformat()
        except ValueError:
            pass
    return datetime.now(NY).date().isoformat()


def in_freshness_scope(rel: str) -> bool:
    if rel.startswith("Persona/Agent_Activity_Log/"):
        return False
    if rel in {"README.md", "AGENTS.md"}:
        return True
    for scope in LIVE_SCOPES:
        if rel == scope or rel.startswith(scope + "/"):
            return True
    for scope in CODE_SCOPES:
        if rel == scope or rel.startswith(scope + "/"):
            return True
    if rel.startswith(".cursor/scripts/") or rel.startswith(".github/"):
        return True
    return False


def audit_freshness(
    root: Path,
    base: str,
    pr_date: str | None = None,
) -> list[str]:
    registered = collect_register_map(root)
    findings: list[str] = []
    pr_day = pull_request_date(root, pr_date)
    for rel in changed_paths(root, base):
        if not in_freshness_scope(rel):
            continue
        path = root / rel
        if not path.is_file():
            continue
        row = covering_row(rel, registered)
        if rel.endswith(".md"):
            new_text = path.read_text(encoding="utf-8")
            old_text = file_at_ref(root, base, rel)
            if old_text is not None and is_header_only_edit(old_text, new_text):
                continue
            meta = parse_front_matter(new_text)
            last_updated = meta.get("last_updated", "")
            if not last_updated:
                continue
            if row is None:
                # Unregistered files are reported by the register audit.
                continue
            if not row.date:
                findings.append(f"{rel}: INDEX row in {row.index} has no date")
                continue
            if row.date < last_updated:
                findings.append(
                    f"{rel}: INDEX row date {row.date} is older than last_updated {last_updated}"
                )
        else:
            if row is None:
                continue
            if not row.date:
                findings.append(f"{rel}: INDEX row in {row.index} has no date")
                continue
            if row.date < pr_day:
                findings.append(
                    f"{rel}: INDEX row date {row.date} is older than pull-request date {pr_day}"
                )
    return findings


def run_live_audit(
    root: Path,
    base: str | None = None,
    pr_date: str | None = None,
) -> AuditResult:
    missing, unregistered = audit_registers(root)
    ceilings = find_stale_ceilings(root)
    freshness: list[str] = []
    if base:
        resolved = resolve_ref(root, base)
        freshness = audit_freshness(root, resolved, pr_date=pr_date)
    return AuditResult(
        missing=missing,
        unregistered=unregistered,
        ceilings=ceilings,
        freshness=freshness,
    )


def format_report(result: AuditResult, root: Path, live_only: bool, base: str | None) -> str:
    out = StringIO()
    mode = "live-only" if live_only else "default"
    out.write(f"README drift audit ({mode}) under {root}\n")
    out.write("LIVE_SCOPES:\n")
    for scope in LIVE_SCOPES:
        out.write(f"  {scope}\n")
    out.write("\n")
    out.write(f"## Register ({len(result.missing)} missing, {len(result.unregistered)} unregistered)\n")
    for item in result.missing:
        out.write(f"  {item}\n")
    for item in result.unregistered:
        out.write(f"  unregistered {item}\n")
    if not result.missing and not result.unregistered:
        out.write("  Register matches on-disk files\n")
    out.write("\n")
    out.write(f"## Decision ceilings ({len(result.ceilings)})\n")
    for item in result.ceilings:
        out.write(f"  {item}\n")
    if not result.ceilings:
        out.write("  No stale README decision ceiling\n")
    out.write("\n")
    if base:
        out.write(f"## INDEX date freshness vs {base} ({len(result.freshness)})\n")
        for item in result.freshness:
            out.write(f"  {item}\n")
        if not result.freshness:
            out.write("  INDEX row dates are current for changed files\n")
        out.write("\n")
    out.write(
        "Summary: "
        f"{len(result.missing)} missing, "
        f"{len(result.unregistered)} unregistered, "
        f"{len(result.ceilings)} stale ceiling(s), "
        f"{len(result.freshness)} stale INDEX date(s)\n"
    )
    return out.getvalue()


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--live-only",
        action="store_true",
        help="Audit LIVE_SCOPES registers, README decision ceilings, and optional INDEX freshness.",
    )
    parser.add_argument(
        "--base",
        help="Git ref. Check INDEX date freshness for files changed since this ref.",
    )
    parser.add_argument(
        "--print-scopes",
        action="store_true",
        help="Print LIVE_SCOPES, one path per line, and exit.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO_ROOT,
        help=argparse.SUPPRESS,
    )
    parser.add_argument(
        "--pr-date",
        help=argparse.SUPPRESS,
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.print_scopes:
        for scope in LIVE_SCOPES:
            print(scope)
        return 0
    if not args.live_only:
        print("Usage: python3 .cursor/scripts/readme_audit_pub.py --live-only [--base <ref>]", file=sys.stderr)
        return 1
    root = args.root.resolve()
    result = run_live_audit(root, base=args.base, pr_date=args.pr_date)
    sys.stdout.write(format_report(result, root, live_only=True, base=args.base))
    if result.failed:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
