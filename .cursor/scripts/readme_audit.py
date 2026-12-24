#!/usr/bin/env python3
"""Audit INDEX.md document registers against on-disk files.

Usage:
    python3 .cursor/scripts/readme_audit.py [domain_path ...]
    python3 .cursor/scripts/readme_audit.py --fix-report PATH
    python3 .cursor/scripts/readme_audit.py --grounding [--strict]

With no arguments, scans all INDEX.md files under the repo root.
`--grounding` audits `agent_grounding` against approval status, doc_type, and
INDEX rank instead of the register; it reports only unless `--strict` is given.
"""

from __future__ import annotations

import re
import sys
from io import StringIO
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MCP_SRC = REPO_ROOT / "artifact-library-mcp" / "src"
if MCP_SRC.is_dir() and str(MCP_SRC) not in sys.path:
    sys.path.insert(0, str(MCP_SRC))

try:
    from artifact_library.audit import run_audit as _library_run_audit
except ImportError:
    _library_run_audit = None  # type: ignore[assignment,misc]

INDEX_NAME = "INDEX.md"
# Agent_Activity_Log: one file per entry (PUB-D-08); entries are not registered one by one.
SKIP_DIRS = {".git", ".cursor", ".agents", ".claude", "archive", "node_modules", "__pycache__", "Agent_Activity_Log"}


def find_indexes(root: Path, scopes: list[Path] | None) -> list[Path]:
    if scopes:
        indexes: list[Path] = []
        for scope in scopes:
            p = (root / scope).resolve()
            if p.is_file() and p.name == INDEX_NAME:
                indexes.append(p)
            elif p.is_dir():
                indexes.extend(sorted(p.rglob(INDEX_NAME)))
            elif (p / INDEX_NAME).exists():
                indexes.append(p / INDEX_NAME)
        return sorted(set(indexes))
    return sorted(root.rglob(INDEX_NAME))


def should_skip(path: Path) -> bool:
    return any(part in SKIP_DIRS for part in path.parts)


def extract_register_section(index_text: str) -> str:
    parts = []
    for heading in (r"## Document register \(on-disk\)", r"## Post register"):
        match = re.search(
            heading + r"\s*(.*?)(?=\n## |\Z)",
            index_text,
            re.DOTALL | re.IGNORECASE,
        )
        if match:
            parts.append(match.group(1))
    return "\n".join(parts)


def extract_register_paths(index_text: str, index_dir: Path) -> set[str]:
    paths: set[str] = set()
    register_section = extract_register_section(index_text)
    link_pattern = re.compile(r"\[`?([^`\]]+)`?\]\(((?:[^()]|\([^()]*\))+)\)")
    for match in link_pattern.finditer(register_section):
        target = match.group(2).split("#")[0].strip()
        if not target or target.startswith("http"):
            continue
        resolved = (index_dir / target).resolve()
        try:
            rel = resolved.relative_to(REPO_ROOT.resolve())
            paths.add(str(rel))
        except ValueError:
            paths.add(target)
    return paths


def list_domain_md_files(domain_dir: Path) -> set[str]:
    files: set[str] = set()
    if not domain_dir.is_dir():
        return files
    for f in domain_dir.rglob("*.md"):
        if should_skip(f):
            continue
        if "archive" in f.parts:
            continue
        try:
            files.add(str(f.relative_to(REPO_ROOT.resolve())))
        except ValueError:
            pass
    return files


def read_pilot_domains(agents_path: Path) -> set[str]:
    if not agents_path.exists():
        return set()
    text = agents_path.read_text(encoding="utf-8")
    paths: set[str] = set()
    for match in re.finditer(r"\[`([^`]+)`\]\(([^)]+INDEX\.md[^)]*)\)", text):
        link = match.group(2)
        link = link.replace("%20", " ")
        if link.startswith("http"):
            continue
        paths.add(link.split("#")[0])
    return paths


def audit_index(index_path: Path) -> dict:
    domain_dir = index_path.parent
    text = index_path.read_text(encoding="utf-8")
    registered = extract_register_paths(text, domain_dir)
    on_disk = list_domain_md_files(domain_dir)
    try:
        rel_index = str(index_path.relative_to(REPO_ROOT.resolve()))
    except ValueError:
        rel_index = str(index_path)
    registered_norm = {p.replace("\\", "/") for p in registered}
    on_disk_norm = {p.replace("\\", "/") for p in on_disk}
    missing = []
    for rel in sorted(registered_norm):
        candidate = (REPO_ROOT / rel).resolve()
        if not candidate.exists():
            missing.append(rel)
    return {
        "index": rel_index,
        "domain": str(domain_dir.relative_to(REPO_ROOT.resolve())),
        "missing_on_disk": missing,
        "unregistered": sorted(on_disk_norm - registered_norm),
    }


def run_audit(scopes: list[Path] | None, out: StringIO) -> int:
    if _library_run_audit is not None:
        scope_strs = [str(s) for s in scopes] if scopes else None
        results, _, report = _library_run_audit(REPO_ROOT, scope_strs)
        out.write(report)
        total_missing = sum(len(r.missing_on_disk) + len(r.routing_missing_on_disk) for r in results)
        return 0 if total_missing == 0 else 2
    indexes = [p for p in find_indexes(REPO_ROOT, scopes) if not should_skip(p)]
    if not indexes:
        out.write("No INDEX.md files found.\n")
        return 1
    out.write(f"Auditing {len(indexes)} INDEX.md file(s) under {REPO_ROOT}\n\n")
    total_missing = 0
    total_unregistered = 0
    for index_path in indexes:
        result = audit_index(index_path)
        missing = result["missing_on_disk"]
        unregistered = result["unregistered"]
        total_missing += len(missing)
        total_unregistered += len(unregistered)
        out.write(f"## {result['index']}\n")
        if missing:
            out.write("  Missing on disk:\n")
            for m in missing:
                out.write(f"    missing {m}\n")
        if unregistered:
            out.write("  Unregistered on disk:\n")
            for u in unregistered:
                out.write(f"    unregistered {u}\n")
        if not missing and not unregistered:
            out.write("  Register matches on-disk files\n")
        out.write("\n")
    out.write(f"Summary: {total_missing} missing, {total_unregistered} unregistered\n")
    return 0 if total_missing == 0 else 2


# A POSIWID diagnostic is citable by default. Facilitation drafts stay non-citable.
NEVER_GROUNDING_DOC_TYPES = {
    "facilitation-draft",
    "session-log",
    "decision-record",
    "decisions-log",
    "spec-planned-update",
    "agent-instructions",
}

GROUNDING_ELIGIBLE_DOC_TYPES = {
    "canonical-spec",
    "posiwid-design",
    "forensic-analysis",
    "procedure",
    "engineering-design",
    "executive-output",
}

GROUNDING_SKIP_DIRS = {".git", ".cursor", "node_modules", "__pycache__"}
FRONT_MATTER_KEY = re.compile(r"^([A-Za-z_][A-Za-z_ ]*):\s*(.*)$")


def read_front_matter(path: Path) -> dict[str, str]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return {}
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


def _is_grounding(meta: dict[str, str]) -> bool:
    return str(meta.get("agent_grounding", "")).strip().lower() == "true"


def _status(meta: dict[str, str]) -> str:
    return str(meta.get("Status", meta.get("status", ""))).strip().lower()


def _doc_type(meta: dict[str, str]) -> str:
    return str(meta.get("doc_type", "")).strip().lower()


def iter_grounding_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        if any(part in GROUNDING_SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        files.append(path)
    return files


def register_rank_map(root: Path) -> dict[str, str]:
    ranks: dict[str, str] = {}
    for index_path in find_indexes(root, None):
        if should_skip(index_path):
            continue
        section = extract_register_section(index_path.read_text(encoding="utf-8"))
        for line in section.splitlines():
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) < 3:
                continue
            link = re.search(r"\[`?([^`\]]+)`?\]\(((?:[^()]|\([^()]*\))+)\)", cells[0])
            if not link:
                continue
            target = link.group(2).split("#")[0].replace("%20", " ").strip()
            if not target or target.startswith("http"):
                continue
            resolved = (index_path.parent / target).resolve()
            try:
                rel = str(resolved.relative_to(root.resolve())).replace("\\", "/")
            except ValueError:
                continue
            ranks[rel] = cells[2]
    return ranks


def audit_grounding(root: Path) -> dict:
    ranks = register_rank_map(root)
    violations: list[tuple[str, str, str]] = []
    advisories: list[tuple[str, str, str]] = []
    pending: dict[tuple[str, str], int] = {}
    for path in iter_grounding_files(root):
        meta = read_front_matter(path)
        if not meta:
            continue
        rel = str(path.relative_to(root)).replace("\\", "/")
        grounding = _is_grounding(meta)
        status = _status(meta)
        doc_type = _doc_type(meta)
        spec_layer = str(meta.get("spec_layer", "")).strip().lower()
        if grounding:
            if "archive" in path.relative_to(root).parts:
                violations.append((rel, "archived-but-grounding", "archive/ paths must not be citable"))
            if status == "draft":
                violations.append((rel, "grounding-before-approval", "agent_grounding: true while Status: Draft"))
            if doc_type in NEVER_GROUNDING_DOC_TYPES:
                violations.append((rel, "never-grounding-doc-type", f"doc_type: {doc_type} is HITL-only"))
            if spec_layer == "planned":
                violations.append((rel, "planned-but-grounding", "planned updates inform; the target chunk executes"))
            if ranks.get(rel, "").strip() not in {"1", "2", ""}:
                advisories.append((rel, "hitl-row-but-grounding", f"INDEX register rank is '{ranks[rel]}' but the file is citable"))
        else:
            if status == "approved" and doc_type in GROUNDING_ELIGIBLE_DOC_TYPES:
                advisories.append((rel, "approved-but-not-grounding", "Status: approved without agent_grounding: true"))
            if ranks.get(rel, "").strip() == "1" and doc_type in GROUNDING_ELIGIBLE_DOC_TYPES:
                advisories.append((rel, "rank-1-but-not-grounding", "INDEX routes this as authoritative but agents may not cite it"))
            if spec_layer in {"official", "chunk"} and status == "draft":
                domain = "/".join(path.relative_to(root).parts[:2])
                authority = str(meta.get("spec_authority", "unknown")).strip().lower()
                pending[(domain, authority)] = pending.get((domain, authority), 0) + 1
    return {"violations": violations, "advisories": advisories, "pending": pending}


def run_grounding_audit(out: StringIO, strict: bool) -> int:
    result = audit_grounding(REPO_ROOT)
    violations = result["violations"]
    advisories = result["advisories"]
    pending = result["pending"]
    out.write(f"Grounding approval audit under {REPO_ROOT}\n\n")
    out.write(f"## Violations ({len(violations)})\n")
    for rel, code, detail in violations:
        out.write(f"  {code}: {rel}\n      {detail}\n")
    if not violations:
        out.write("  No file claims grounding without approval\n")
    out.write("\n")
    out.write(f"## Advisories ({len(advisories)})\n")
    for rel, code, detail in advisories:
        out.write(f"  {code}: {rel}\n      {detail}\n")
    if not advisories:
        out.write("  INDEX rank and front matter agree\n")
    out.write("\n")
    total_pending = sum(pending.values())
    out.write(f"## Awaiting HITL approval ({total_pending} specification file(s))\n")
    for (domain, authority), count in sorted(pending.items()):
        out.write(f"  {domain} - {authority} - {count} file(s) Draft / non-grounding\n")
    if not pending:
        out.write("  No Draft specification files pending approval\n")
    out.write("\n")
    out.write(f"Summary: {len(violations)} violation(s), {len(advisories)} advisory(ies), {total_pending} file(s) awaiting approval\n")
    if violations and strict:
        return 2
    return 0


def main() -> int:
    args = sys.argv[1:]
    fix_report: Path | None = None
    scopes: list[Path] | None = None
    if "--fix-report" in args:
        idx = args.index("--fix-report")
        if idx + 1 >= len(args):
            print("Usage: --fix-report PATH", file=sys.stderr)
            return 1
        fix_report = Path(args[idx + 1])
        args = args[:idx] + args[idx + 2 :]
    grounding = "--grounding" in args
    strict = "--strict" in args
    args = [a for a in args if a not in {"--grounding", "--strict"}]
    if args:
        scopes = [Path(a) for a in args]
    buffer = StringIO()
    if grounding:
        code = run_grounding_audit(buffer, strict)
    else:
        code = run_audit(scopes, buffer)
    report = buffer.getvalue()
    print(report, end="")
    if fix_report:
        fix_report.parent.mkdir(parents=True, exist_ok=True)
        fix_report.write_text(report, encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
