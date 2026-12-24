#!/usr/bin/env python3
"""Fail a pull request that reuses a decision ID.

Compares decision-table IDs on the base commit with the pull-request head.

A decision ID lives in the Decision cell of a table whose header is
Date | Decision | Rationale | Status | Superseded by, or that header
plus Requester | Approver. That cell is the second column. The date
column and the Superseded-by column are not IDs. A seven-column table
is still checked. Open-question tables are ignored.

Fails only when:
- an ID newly introduced on the head already belongs to a different row
  on the base branch, or
- the head has more copies of an ID than the base branch (a duplicate
  introduced by the pull request).

Duplicates that already exist on the base branch are printed as notes and
do not fail the check. Do not renumber those; supersede them.

Usage (repo root):
    python3 scripts/check_decision_id_collisions.py <base-sha> <head-sha>
    python3 scripts/check_decision_id_collisions.py --audit <sha>

Exit 0 = no new collision. Exit 1 = renumber from DECISIONS.md on main plus open pull requests.
Exit 2 = usage or git error.
Rollback: revert the pull request that added this file and
.github/workflows/decision-id-collision.yml.
"""
from __future__ import annotations

import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass


DECISION_HEADERS = ["date", "decision", "rationale", "status", "superseded by"]
DECISION_PARTY_HEADERS = ["requester", "approver"]
DECISION_ID_RE = re.compile(
    r"^\**\s*([A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*-D-\d+[a-z]?)\s*\**\s*[—–-]\s*(.+)$"
)
SKILL = "decision-review (.agents/skills/decision-review/SKILL.md)"
SKIP_ROOTS = {"Archive", ".cursor", ".git"}


@dataclass(frozen=True)
class DecisionRow:
    path: str
    line_no: int
    decision_id: str
    raw: str

    @property
    def location(self) -> str:
        return f"{self.path}:{self.line_no}"


def _split_row(line: str) -> list[str]:
    """Split a table row on pipes that are not escaped and not inside backticks."""
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells: list[str] = []
    buf: list[str] = []
    in_code = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def _is_separator(line: str) -> bool:
    cells = _split_row(line)
    if not cells:
        return False
    kept = [cell for cell in cells if cell != ""]
    if not kept:
        return False
    return all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in kept)


def _content_start(lines: list[str]) -> int:
    """Index of the first line after a leading front-matter block."""
    if not lines or lines[0].strip() != "---":
        return 0
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return index + 1
    return 0


def is_decision_header(headers: list[str]) -> bool:
    """True for the five-column header and for Requester | Approver appended."""
    return headers == DECISION_HEADERS or headers == DECISION_HEADERS + DECISION_PARTY_HEADERS


def parse_decision_rows(path: str, text: str) -> list[DecisionRow]:
    """Return one row per decision ID in the standard decision tables."""
    if text.startswith("\ufeff"):
        text = text[1:]
    lines = text.splitlines()
    rows: list[DecisionRow] = []
    i = _content_start(lines)
    while i < len(lines):
        line = lines[i]
        if "|" in line and i + 1 < len(lines) and _is_separator(lines[i + 1]):
            headers = [cell.strip().lower() for cell in _split_row(line)]
            is_decision = is_decision_header(headers)
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                if is_decision:
                    cells = _split_row(lines[i])
                    if len(cells) >= 2:
                        match = DECISION_ID_RE.match(cells[1])
                        if match:
                            rows.append(
                                DecisionRow(
                                    path=path,
                                    line_no=i + 1,
                                    decision_id=match.group(1),
                                    raw=lines[i].strip(),
                                )
                            )
                i += 1
            continue
        i += 1
    return rows


def _rows_by_file(files: dict[str, str]) -> list[DecisionRow]:
    rows: list[DecisionRow] = []
    for path in sorted(files):
        rows.extend(parse_decision_rows(path, files[path]))
    return rows


def duplicate_groups(rows: list[DecisionRow]) -> dict[str, list[DecisionRow]]:
    grouped: dict[str, list[DecisionRow]] = defaultdict(list)
    for row in rows:
        grouped[row.decision_id].append(row)
    return {decision_id: found for decision_id, found in grouped.items() if len(found) > 1}


def find_problems(base_files: dict[str, str], head_files: dict[str, str]) -> list[str]:
    """Problems introduced by head relative to base. Empty means pass."""
    base_rows = _rows_by_file(base_files)
    head_rows = _rows_by_file(head_files)
    base_counts: dict[str, int] = defaultdict(int)
    for row in base_rows:
        base_counts[row.decision_id] += 1
    head_counts: dict[str, int] = defaultdict(int)
    for row in head_rows:
        head_counts[row.decision_id] += 1

    unused = list(range(len(base_rows)))
    paired: set[int] = set()

    def take(pred) -> bool:
        for index in unused:
            if pred(base_rows[index]):
                unused.remove(index)
                return True
        return False

    for head_index, head in enumerate(head_rows):
        if take(lambda base, head=head: base.path == head.path and base.decision_id == head.decision_id and base.raw == head.raw):
            paired.add(head_index)
    for head_index, head in enumerate(head_rows):
        if head_index in paired:
            continue
        if take(lambda base, head=head: base.path == head.path and base.decision_id == head.decision_id):
            paired.add(head_index)
    for head_index, head in enumerate(head_rows):
        if head_index in paired:
            continue
        if take(lambda base, head=head: base.decision_id == head.decision_id):
            paired.add(head_index)

    problems: list[str] = []
    for head_index, head in enumerate(head_rows):
        if head_index in paired:
            continue
        if base_counts[head.decision_id] == 0:
            continue
        others = ", ".join(row.location for row in base_rows if row.decision_id == head.decision_id)
        problems.append(
            f"FAIL: decision ID {head.decision_id} introduced at {head.location} "
            f"already exists on the base branch ({others}). "
            f"Renumber per {SKILL}."
        )

    for decision_id in sorted(head_counts):
        head_n = head_counts[decision_id]
        base_n = base_counts[decision_id]
        if head_n > 1 and head_n > base_n:
            places = ", ".join(row.location for row in head_rows if row.decision_id == decision_id)
            problems.append(
                f"FAIL: decision ID {decision_id} is duplicated on the pull request head "
                f"({head_n} rows: {places}; base has {base_n}). "
                f"Renumber per {SKILL}."
            )
    return problems


def format_existing(rows: list[DecisionRow]) -> list[str]:
    notes: list[str] = []
    groups = duplicate_groups(rows)
    if not groups:
        return notes
    notes.append(
        "NOTE: the base branch already has duplicate decision IDs. "
        "This check does not fail for those. Do not renumber a merged ID; supersede it."
    )
    for decision_id in sorted(groups):
        places = ", ".join(row.location for row in groups[decision_id])
        notes.append(f"NOTE: {decision_id} ({places})")
    return notes


def _git(args: list[str]) -> str:
    try:
        return subprocess.check_output(["git", *args], text=True, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as exc:
        err = exc.stderr.strip() or f"git {' '.join(args)} failed"
        raise RuntimeError(err) from exc


def load_tree(sha: str) -> dict[str, str]:
    listing = _git(["ls-tree", "-r", "--name-only", sha])
    files: dict[str, str] = {}
    for path in listing.splitlines():
        name = path.rsplit("/", 1)[-1]
        if name != "DECISIONS.md":
            continue
        if path.split("/", 1)[0] in SKIP_ROOTS:
            continue
        files[path] = _git(["show", f"{sha}:{path}"])
    return files


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[1] == "--audit":
        try:
            files = load_tree(argv[2])
        except RuntimeError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
        notes = format_existing(_rows_by_file(files))
        if not notes:
            print("OK: no duplicate decision IDs in this tree.")
            return 0
        print("\n".join(notes))
        return 0
    if len(argv) != 3:
        print(__doc__)
        return 2
    base, head = argv[1], argv[2]
    try:
        base_files = load_tree(base)
        head_files = load_tree(head)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    for note in format_existing(_rows_by_file(base_files)):
        print(note)
    problems = find_problems(base_files, head_files)
    if problems:
        print("\n".join(problems))
        print(f"FAIL: {len(problems)} decision-ID problem(s). Renumber per {SKILL}.")
        return 1
    print("OK: no new decision-ID collision with the base branch, and no new duplicate on the head.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
