#!/usr/bin/env python3
"""Unit tests for .cursor/scripts/readme_audit_pub.py."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "readme_audit_pub.py"
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SCRIPT.parent))
import readme_audit_pub as audit  # noqa: E402


INDEX_HEADER = """\
---
title: Sample — Domain Index
doc_type: readme-index
domain: sample
status: Active
contributed_by: Marc Dugas
last_updated: {date}
agent_grounding: true
agent_maintenance: true
---

# Sample — Domain Index

## Document register (on-disk)

| File | Date | authority_rank | Description |
|------|------|----------------|-------------|
"""

README_HEADER = """\
---
title: Sample — Overview
doc_type: readme-index
domain: sample
status: Active
contributed_by: Marc Dugas
last_updated: {date}
agent_grounding: true
agent_maintenance: true
---

# Sample

{body}
"""

DECISIONS = """\
---
title: Sample — Decisions Log
doc_type: decisions-log
domain: sample
status: Active
contributed_by: Marc Dugas
last_updated: 2027-01-02
agent_grounding: false
agent_maintenance: true
---

# Decisions

| Date | Decision | Rationale | Status | Superseded by |
|------|----------|-----------|--------|---------------|
| 2026-12-29 | PUB-D-47 — Prior adopted row | Because | adopted |  |
"""


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(text).lstrip("\n"), encoding="utf-8")


def git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True)


class LiveScopesTests(unittest.TestCase):
    def test_live_scopes_are_the_canonical_list(self) -> None:
        self.assertEqual(
            audit.LIVE_SCOPES,
            (
                "Persona",
                "Reference",
                "Workstreams/Sisyphusdev_Site",
                "Workstreams/POSIWID_Analysis",
                "Workstreams/Goal_Agent",
                "Workstreams/Blog",
                "Workstreams/Product_Lifecycle",
            ),
        )

    def test_live_scopes_exist_on_disk(self) -> None:
        for scope in audit.LIVE_SCOPES:
            self.assertTrue((REPO / scope / "INDEX.md").is_file(), scope)
            self.assertTrue((REPO / scope / "README.md").is_file(), scope)

    def test_print_scopes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--print-scopes"],
            cwd=REPO,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(proc.stdout.splitlines(), list(audit.LIVE_SCOPES))


class CeilingTests(unittest.TestCase):
    def test_range_below_highest_adopted_is_stale(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "Persona" / "DECISIONS.md", DECISIONS)
            write(
                root / "README.md",
                README_HEADER.format(date="2027-01-02", body="Rules PUB-D-01 through PUB-D-10."),
            )
            for scope in audit.LIVE_SCOPES:
                write(root / scope / "README.md", README_HEADER.format(date="2027-01-02", body="No ceiling."))
                write(
                    root / scope / "INDEX.md",
                    INDEX_HEADER.format(date="2027-01-02")
                    + "| [`INDEX.md`](INDEX.md) | 2027-01-02 | 1 | This file |\n"
                    + "| [`README.md`](README.md) | 2027-01-02 | — | Overview |\n",
                )
            findings = audit.find_stale_ceilings(root)
            self.assertTrue(any("PUB-D-01 through PUB-D-10" in item for item in findings), findings)

    def test_through_bound_below_highest_adopted_is_stale(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "Persona" / "DECISIONS.md", DECISIONS)
            write(
                root / "README.md",
                README_HEADER.format(date="2027-01-02", body="Adopted through PUB-D-10."),
            )
            for scope in audit.LIVE_SCOPES:
                write(root / scope / "README.md", README_HEADER.format(date="2027-01-02", body="No ceiling."))
            findings = audit.find_stale_ceilings(root)
            self.assertTrue(any("through PUB-D-10" in item for item in findings), findings)

    def test_current_ceiling_is_not_stale(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "Persona" / "DECISIONS.md", DECISIONS)
            write(
                root / "README.md",
                README_HEADER.format(date="2027-01-02", body="Adopted through PUB-D-47."),
            )
            for scope in audit.LIVE_SCOPES:
                write(root / scope / "README.md", README_HEADER.format(date="2027-01-02", body="No ceiling."))
            self.assertEqual(audit.find_stale_ceilings(root), [])


class RegisterAndFreshnessTests(unittest.TestCase):
    def _seed_repo(self, root: Path) -> None:
        write(root / "Persona" / "DECISIONS.md", DECISIONS)
        write(root / "README.md", README_HEADER.format(date="2027-01-02", body="Router."))
        write(root / "AGENTS.md", "---\ntitle: Agent instructions\n---\n\n# Agents\n")
        for scope in audit.LIVE_SCOPES:
            write(
                root / scope / "README.md",
                README_HEADER.format(date="2027-01-02", body="Domain overview."),
            )
            write(
                root / scope / "INDEX.md",
                INDEX_HEADER.format(date="2027-01-02")
                + "| [`INDEX.md`](INDEX.md) | 2027-01-02 | 1 | This file |\n"
                + "| [`README.md`](README.md) | 2027-01-02 | — | Overview |\n"
                + (
                    "| [`DECISIONS.md`](DECISIONS.md) | 2027-01-02 | — | HITL |\n"
                    if scope == "Persona"
                    else ""
                ),
            )
            if scope != "Persona":
                write(
                    root / scope / "DECISIONS.md",
                    DECISIONS.replace("domain: sample", f"domain: {scope.split('/')[-1]}"),
                )
                index = (root / scope / "INDEX.md").read_text(encoding="utf-8")
                (root / scope / "INDEX.md").write_text(
                    index + "| [`DECISIONS.md`](DECISIONS.md) | 2027-01-02 | — | HITL |\n",
                    encoding="utf-8",
                )
        write(root / "scripts" / "skill_eval" / "eval_v1.py", "print('ok')\n")
        write(root / "scripts" / "tests" / "test_sample.py", "print('ok')\n")
        persona_index = (root / "Persona" / "INDEX.md").read_text(encoding="utf-8")
        (root / "Persona" / "INDEX.md").write_text(
            persona_index
            + "| [`../scripts/skill_eval/`](../scripts/skill_eval/) | 2027-01-02 | — | Harness folder |\n"
            + "| [`../scripts/tests/`](../scripts/tests/) | 2027-01-02 | — | Unit tests folder |\n",
            encoding="utf-8",
        )

    def test_folder_rows_cover_code_folders(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._seed_repo(root)
            missing, unregistered = audit.audit_registers(root)
            self.assertEqual(missing, [])
            self.assertEqual(unregistered, [])

    def test_unregistered_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._seed_repo(root)
            write(root / "Persona" / "orphan.md", README_HEADER.format(date="2027-01-02", body="Orphan."))
            missing, unregistered = audit.audit_registers(root)
            self.assertEqual(missing, [])
            self.assertIn("Persona/orphan.md", unregistered)

    def test_header_only_edit_is_exempt(self) -> None:
        old = README_HEADER.format(date="2026-12-15", body="Same body.")
        new = old.replace("contributed_by: Marc Dugas", "contributed_by: Marc Dugas\nagent_maintenance: true")
        # Keep last_updated unchanged.
        self.assertTrue(audit.is_header_only_edit(old, new))

    def test_freshness_fails_when_index_date_lags_last_updated(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._seed_repo(root)
            git(root, "init")
            git(root, "config", "user.email", "agent@example.com")
            git(root, "config", "user.name", "Agent")
            git(root, "add", ".")
            git(root, "commit", "-m", "base")
            write(
                root / "Persona" / "README.md",
                README_HEADER.format(date="2027-01-02", body="Changed body."),
            )
            # Leave the INDEX row date behind last_updated.
            index = (root / "Persona" / "INDEX.md").read_text(encoding="utf-8")
            (root / "Persona" / "INDEX.md").write_text(
                index.replace(
                    "| [`README.md`](README.md) | 2027-01-02 | — | Overview |",
                    "| [`README.md`](README.md) | 2026-12-15 | — | Overview |",
                ),
                encoding="utf-8",
            )
            git(root, "add", ".")
            git(root, "commit", "-m", "change readme")
            findings = audit.audit_freshness(root, "HEAD~1", pr_date="2027-01-02")
            self.assertTrue(
                any("Persona/README.md" in item and "older than last_updated" in item for item in findings),
                findings,
            )

    def test_non_markdown_index_date_older_than_pr_date_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._seed_repo(root)
            git(root, "init")
            git(root, "config", "user.email", "agent@example.com")
            git(root, "config", "user.name", "Agent")
            git(root, "add", ".")
            git(root, "commit", "-m", "base")
            write(root / "scripts" / "skill_eval" / "eval_v1.py", "print('changed')\n")
            index = (root / "Persona" / "INDEX.md").read_text(encoding="utf-8")
            (root / "Persona" / "INDEX.md").write_text(
                index.replace(
                    "| [`../scripts/skill_eval/`](../scripts/skill_eval/) | 2027-01-02 | — | Harness folder |",
                    "| [`../scripts/skill_eval/`](../scripts/skill_eval/) | 2026-12-24 | — | Harness folder |",
                ),
                encoding="utf-8",
            )
            git(root, "add", ".")
            git(root, "commit", "-m", "change script")
            findings = audit.audit_freshness(root, "HEAD~1", pr_date="2027-01-02")
            self.assertTrue(
                any("scripts/skill_eval/eval_v1.py" in item and "pull-request date" in item for item in findings),
                findings,
            )


class RepoLiveOnlyTests(unittest.TestCase):
    def test_live_only_passes_on_this_repository(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--live-only"],
            cwd=REPO,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("0 missing, 0 unregistered", proc.stdout)


if __name__ == "__main__":
    unittest.main()
