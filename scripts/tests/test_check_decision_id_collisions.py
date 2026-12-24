#!/usr/bin/env python3
"""Unit tests for scripts/check_decision_id_collisions.py."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_decision_id_collisions as check


HEADER = """\
| Date | Decision | Rationale | Status | Superseded by |
|------|----------|-----------|--------|---------------|
"""


def table(*rows: str) -> str:
    body = "\n".join(rows)
    return f"---\nStatus: Active\n---\n\n{HEADER}{body}\n"


def row(decision_id: str, title: str, rationale: str = "Because", status: str = "proposed") -> str:
    return f"| 2026-11-26 | {decision_id} — {title} | {rationale} | {status} | |"


class FindProblemsTest(unittest.TestCase):
    def test_unchanged_tree_passes(self) -> None:
        files = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-02", "Two"))}
        self.assertEqual(check.find_problems(files, files), [])

    def test_new_free_id_passes(self) -> None:
        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"))}
        head = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-41", "Agents number rows"))}
        self.assertEqual(check.find_problems(base, head), [])

    def test_edited_rationale_keeps_id(self) -> None:
        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One", "Old"))}
        head = {"Persona/DECISIONS.md": table(row("PER-D-01", "One", "New rationale"))}
        self.assertEqual(check.find_problems(base, head), [])

    def test_renumber_to_a_free_id_passes(self) -> None:
        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-02", "Two"))}
        head = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-09", "Two"))}
        self.assertEqual(check.find_problems(base, head), [])

    def test_new_row_collides_with_a_different_base_row(self) -> None:
        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"))}
        head = {
            "Persona/DECISIONS.md": table(row("PER-D-01", "One")),
            "Workstreams/Other/DECISIONS.md": table(row("PER-D-01", "Copy")),
        }
        problems = check.find_problems(base, head)
        self.assertTrue(any("PER-D-01" in item and "already exists" in item for item in problems))
        self.assertTrue(any("decision-review" in item for item in problems))

    def test_changed_id_collides_with_a_different_base_row(self) -> None:
        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-02", "Two"))}
        head = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-01", "Two"))}
        problems = check.find_problems(base, head)
        self.assertTrue(any("already exists" in item for item in problems))
        self.assertTrue(any("duplicated" in item for item in problems))

    def test_duplicate_new_id_on_the_head(self) -> None:
        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"))}
        head = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-41", "A"), row("PER-D-41", "B"))}
        problems = check.find_problems(base, head)
        self.assertEqual(len(problems), 1)
        self.assertIn("duplicated", problems[0])
        self.assertIn("PER-D-41", problems[0])

    def test_preexisting_duplicate_does_not_fail(self) -> None:
        text = table(row("PER-D-01", "One"), row("PER-D-01", "Also one"))
        files = {"Persona/DECISIONS.md": text}
        self.assertEqual(check.find_problems(files, files), [])
        notes = check.format_existing(check._rows_by_file(files))
        self.assertTrue(any("PER-D-01" in note for note in notes))

    def test_adding_a_third_copy_of_a_preexisting_duplicate_fails(self) -> None:
        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-01", "Also"))}
        head = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"), row("PER-D-01", "Also"), row("PER-D-01", "Third"))}
        problems = check.find_problems(base, head)
        self.assertTrue(problems)

    def test_rationale_and_superseded_by_are_not_row_ids(self) -> None:
        text = table(
            "| 2026-11-26 | PER-D-01 — One | Mentions PER-D-99 in passing | superseded | PER-D-02 |"
        )
        rows = check.parse_decision_rows("Persona/DECISIONS.md", text)
        self.assertEqual([row.decision_id for row in rows], ["PER-D-01"])

    def test_other_tables_are_ignored(self) -> None:
        text = table(row("PER-D-01", "One")) + textwrap.dedent(
            """\

            | ID | Note |
            |----|------|
            | PER-D-99 — Not a decision row | ignore |
            """
        )
        rows = check.parse_decision_rows("Persona/DECISIONS.md", text)
        self.assertEqual([row.decision_id for row in rows], ["PER-D-01"])

    def test_id_with_hyphenated_prefix(self) -> None:
        rows = check.parse_decision_rows("X/DECISIONS.md", table(row("SITE-D-14", "Import")))
        self.assertEqual(rows[0].decision_id, "SITE-D-14")

    def test_seven_column_fixture_is_not_skipped(self) -> None:
        fixture = Path(__file__).resolve().parents[1] / "tests/fixtures/decisions_seven_column.md"
        rows = check.parse_decision_rows("Persona/DECISIONS.md", fixture.read_text(encoding="utf-8"))
        self.assertEqual(
            [row.decision_id for row in rows],
            ["FIX-D-01", "FIX-D-02", "FIX-D-03", "FIX-D-04"],
        )

    def test_seven_column_head_is_checked_for_collisions(self) -> None:
        header = (
            "| Date | Decision | Rationale | Status | Superseded by | Requester | Approver |\n"
            "|------|----------|-----------|--------|---------------|-----------|----------|\n"
        )

        def seven(*body: str) -> str:
            return "---\nStatus: Active\n---\n\n" + header + "\n".join(body) + "\n"

        def row7(decision_id: str, title: str) -> str:
            return (
                f"| 2026-11-26 | {decision_id} — {title} | Because | proposed | "
                f"| Cursor_cloud_agent | Marc Dugas |"
            )

        base = {"Persona/DECISIONS.md": table(row("PER-D-01", "One"))}
        head = {
            "Persona/DECISIONS.md": seven(row7("PER-D-01", "One"), row7("PER-D-01", "Copy")),
        }
        problems = check.find_problems(base, head)
        self.assertTrue(problems)
        self.assertTrue(any("PER-D-01" in item for item in problems))


class CliTest(unittest.TestCase):
    def test_same_commit_exits_0_and_collision_exits_1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=repo, check=True)
            decisions = repo / "Persona"
            decisions.mkdir()
            (decisions / "DECISIONS.md").write_text(table(row("PER-D-01", "One")), encoding="utf-8")
            subprocess.run(["git", "add", "Persona/DECISIONS.md"], cwd=repo, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=repo, check=True)
            base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
            script = Path(__file__).resolve().parents[1] / "check_decision_id_collisions.py"
            same = subprocess.run(
                [sys.executable, str(script), base, base],
                cwd=repo,
                text=True,
                capture_output=True,
            )
            self.assertEqual(same.returncode, 0, same.stdout + same.stderr)
            self.assertIn("OK:", same.stdout)

            (decisions / "DECISIONS.md").write_text(
                table(row("PER-D-01", "One"), row("PER-D-01", "Copy")),
                encoding="utf-8",
            )
            subprocess.run(["git", "add", "Persona/DECISIONS.md"], cwd=repo, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "collide"], cwd=repo, check=True)
            head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
            bad = subprocess.run(
                [sys.executable, str(script), base, head],
                cwd=repo,
                text=True,
                capture_output=True,
            )
            self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)
            self.assertIn("decision-review", bad.stdout)
            self.assertIn("PER-D-01", bad.stdout)


if __name__ == "__main__":
    unittest.main()
